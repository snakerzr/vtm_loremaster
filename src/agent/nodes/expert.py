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
            "Set to True if relevant information for answering the question was found. "
            "Otherwise, set to False."
        )
    )
    facts: list[str] = Field(
        description=("List of extracted factual statements. Leave empty if has_facts=False."),
        default_factory=list,
    )


def create_expert_node(expert_config: ExpertConfig):
    """
    Create an expert node bound to a specific configuration (expert_config).
    """

    async def expert_node(state: VTMState, config: RunnableConfig):
        logger.debug("\n--- [EXPERT: %s] Starting work ---", expert_config.id)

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

Player's original question: {last_human_text(state["messages"])}

Current facts on the blackboard from other experts:
{facts_str}

Your task:
Call the `read_document` tool to read the relevant files.
Then extract factual statements based on what you read.
Never invent rules; use only information from the files!
"""
        logger.debug("[%s] Requesting LLM document selection / tool_calls...", expert_config.id)
        response = await llm_with_tools.ainvoke([SystemMessage(content=prompt)])
        logger.debug(
            "[%s] First-step response: tool_calls=%s",
            expert_config.id,
            len(response.tool_calls) if response.tool_calls else 0,
        )

        bb_events: list[dict] = []
        if response.tool_calls:

            async def process_tool_call(tool_call) -> dict | None:
                doc_id = tool_call["args"].get("document_id")
                if not doc_id:
                    logger.warning(
                        "[%s] Received tool call without document_id: %s",
                        expert_config.id,
                        tool_call,
                    )
                    return None

                logger.debug("[%s] Reading document: %s", expert_config.id, doc_id)

                tool_result = await expert_config.tool.ainvoke(tool_call["args"])

                analysis_prompt = (
                    f"{prompt}\n\nYou have just read the document '{doc_id}'. "
                    f"Here is its content:\n{tool_result}\n\n"
                    "Extract factual statements relevant to answering the question."
                )

                analysis_response = await structured_llm.ainvoke(
                    [SystemMessage(content=analysis_prompt)]
                )
                logger.debug(
                    "[%s] Fact extraction from %s completed. Facts found: %s",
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
                    "Extract factual statements from the following text, if any are present. "
                    f"Text:\n{response.content}"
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
            "[%s] Finished work. New facts found: %d. Facts: %s",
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
