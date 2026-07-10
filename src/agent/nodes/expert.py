import asyncio
import json
import logging

from langchain_core.messages import SystemMessage
from langchain_core.runnables import RunnableConfig
from pydantic import BaseModel, Field
from src.agent.blackboard import facts_from_blackboard
from src.agent.messages import last_human_text
from src.agent.state import VTMState
from src.agent.types import ExpertConfig

logger = logging.getLogger(__name__)


class ExtractedFacts(BaseModel):
    has_facts: bool = Field(
        description=(
            "Установи в True, если найдена релевантная информация для ответа на вопрос. "
            "Иначе False."
        )
    )
    facts: list[str] = Field(
        description=("Список извлеченных сухих фактов. Оставь пустым, если has_facts=False."),
        default_factory=list,
    )


def create_expert_node(expert_config: ExpertConfig):
    """
    Создает узел эксперта, привязывая его к конкретному конфигу (expert_config).
    """

    async def expert_node(state: VTMState, config: RunnableConfig):
        logger.debug("\n--- [ЭКСПЕРТ: %s] Начинает работу ---", expert_config.id)

        llm = config["configurable"].get("llm")
        llm_with_tools = llm.bind_tools([expert_config.tool])

        structured_llm = llm.with_structured_output(
            ExtractedFacts,
            method="json_schema",
            strict=True,
        )

        facts_str = json.dumps(
            facts_from_blackboard(state.get("blackboard", [])), ensure_ascii=False
        )
        prompt = f"""{expert_config.system_prompt}

Исходный вопрос игрока: {last_human_text(state["messages"])}

Текущие факты на доске от других экспертов:
{facts_str}

Твоя задача:
Вызови инструмент `read_document`, чтобы прочитать нужные файлы.
Затем на основе прочитанного выдели сухие факты.
Никогда не выдумывай правила, бери их только из файлов!
"""
        logger.debug("[%s] Запрос к LLM (выбор документа / tool_calls)...", expert_config.id)
        response = await llm_with_tools.ainvoke([SystemMessage(content=prompt)])
        logger.debug(
            "[%s] Ответ первого шага: tool_calls=%s",
            expert_config.id,
            len(response.tool_calls) if response.tool_calls else 0,
        )

        bb_events: list[dict] = []
        if response.tool_calls:

            async def process_tool_call(tool_call) -> dict | None:
                doc_id = tool_call["args"].get("document_id")
                if not doc_id:
                    logger.warning(
                        "[%s] Получен вызов инструмента без document_id: %s",
                        expert_config.id,
                        tool_call,
                    )
                    return None

                logger.debug("[%s] Читает документ: %s", expert_config.id, doc_id)

                tool_result = await expert_config.tool.ainvoke(tool_call["args"])

                analysis_prompt = (
                    f"{prompt}\n\nТы только что прочитал документ '{doc_id}'. "
                    f"Вот его содержимое:\n{tool_result}\n\n"
                    "Выдели сухие факты для ответа на вопрос."
                )

                analysis_response = await structured_llm.ainvoke(
                    [SystemMessage(content=analysis_prompt)]
                )
                logger.debug(
                    "[%s] Извлечение фактов из %s завершено. Найдено: %s",
                    expert_config.id,
                    doc_id,
                    analysis_response.has_facts,
                )
                return {
                    "document_id": doc_id,
                    "has_facts": analysis_response.has_facts,
                    "facts": analysis_response.facts,
                }

            tasks = [process_tool_call(tc) for tc in response.tool_calls]
            results = await asyncio.gather(*tasks)

            bb_events = [r for r in results if r is not None]
        else:
            if response.content.strip():
                extract_prompt = (
                    "Извлеки сухие факты из следующего текста, если они там есть. "
                    f"Текст:\n{response.content}"
                )
                analysis_response = await structured_llm.ainvoke(
                    [SystemMessage(content=extract_prompt)]
                )
                has_facts = analysis_response.has_facts
                facts = analysis_response.facts
            else:
                has_facts = False
                facts = []

            bb_events.append(
                {
                    "no_tool_call": True,
                    "has_facts": has_facts,
                    "facts": facts,
                }
            )

        all_facts = [f for ev in bb_events for f in ev.get("facts", [])]
        logger.debug(
            "[%s] Завершил работу. Найдено новых фактов: %d. Факты: %s",
            expert_config.id,
            len(all_facts),
            all_facts,
        )
        return {
            "blackboard": [
                {
                    "type": "expert",
                    "expert_id": expert_config.id,
                    "events": bb_events,
                }
            ],
        }

    return expert_node
