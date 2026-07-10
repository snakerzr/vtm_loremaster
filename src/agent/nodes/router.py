# ruff: noqa: E501
import logging

from langchain_core.messages import SystemMessage
from langchain_core.runnables import RunnableConfig
from pydantic import BaseModel, Field, create_model
from src.agent.blackboard import facts_from_blackboard
from src.agent.messages import last_human_text
from src.agent.state import VTMState

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """Ты — Главный Мастер (Рассказчик) игры Vampire: The Masquerade V5.
Твоя задача — проанализировать вопрос игрока и решить, кто из твоих экспертов должен найти правила в книгах.

Вопрос игрока: "{question}"

Уже найденные факты от экспертов (на предыдущих шагах):
{facts_text}

Твои доступные эксперты:
{available_experts}

ИНСТРУКЦИЯ:
1. Прочитай вопрос и найденные факты.
2. Если в фактах УЖЕ ЕСТЬ полная информация для ответа — верни пустой список [].
3. Если нужной информации не хватает — верни список ID тех экспертов, к чьей зоне ответственности относится вопрос.

ЛОГИКА ВЫБОРА ЭКСПЕРТОВ (Важно):
{routing_rules_text}

ПРИМЕРЫ (Кого вызывать):
- Вопрос: "Сколько кубиков бросать на уклонение от выстрела?" -> ['mechanics_expert'] (базовая механика боя)
- Вопрос: "Зачем Тореадорам нужно искусство и почему они могут впадать в транс?" -> ['clans_expert'] (описание клановой компульсии)
- Вопрос: "Как работает способность 'Eyes of the Beast' из Анимализма?" -> ['disciplines_expert'] (чистое описание силы дисциплины)
- Вопрос: "Может ли вампир с дисциплиной Fortitude поглощать аггравированный урон?" -> ['disciplines_expert', 'mechanics_expert'] (нужно знать описание Fortitude и общие правила аггравированного урона)
- Вопрос: "Что будет, если я провалю Rouse Check при активации Celerity?" -> ['disciplines_expert', 'mechanics_expert'] (Celerity — это дисциплина, а Rouse Check — общая механика)
- Вопрос: "Как работает кровавый критический успех (Messy Critical) у Тремеров при касте Ритуала?" -> ['clans_expert', 'disciplines_expert', 'mechanics_expert'] (Messy Critical — механика, Тремеры — клан, Ритуал — дисциплина)
- Вопрос: "Могу ли я использовать Blood Surge, чтобы увеличить бросок Убеждения (Persuasion)?" -> ['mechanics_expert', 'skills_expert'] (Blood Surge и проверки навыков — это базовые правила)
- Вопрос: "На каком уровне Доминирования доступна способность стирания памяти?" -> ['disciplines_expert'] (вопрос по структуре дисциплины)
- Вопрос: "Какое клановое проклятье (Bane) у Бану Хаким и как оно влияет на питание?" -> ['clans_expert', 'mechanics_expert'] (Bane — это кланы, а механика питания/голода — это правила)
- Вопрос: "Какие амальгамы можно взять, если у меня есть Protean и Dominate?" -> ['disciplines_expert'] (Амальгамы — это механика дисциплин)
- Вопрос: "Что такое Диаблери и почему оно запрещено?" -> ['lore_expert']
- Вопрос: "Кто такой Каин в мифологии вампиров?" -> ['lore_expert']
- Вопрос: "Чем Камарилья отличается от Движения Анархов?" -> ['factions_expert']
- Вопрос: "Как Вторая Инквизиция выслеживает вампиров?" -> ['factions_expert']
- Вопрос: "Для чего используется атрибут Wits?" -> ['attributes_expert']"""


def get_router_schema(agent_ids: list[str]) -> type[BaseModel]:
    """
    Фабрика, которая возвращает динамический класс Pydantic для Роутера.
    В описание поля (description) подставляются доступные ID агентов,
    чтобы LLM знала, из чего выбирать.
    """
    dynamic_description = (
        f"Список ID экспертов, которых нужно позвать. "
        f"Доступные варианты (выбирай строго из них): {agent_ids}. "
        f"Верни пустой список [], если собрано достаточно фактов."
    )

    DynamicRouterDecision = create_model(
        "RouterDecision",
        next_agents=(list[str], Field(description=dynamic_description)),
    )

    return DynamicRouterDecision


def create_router_node(agents: list):
    """
    Создает узел роутера.
    """
    agent_ids = [a.id for a in agents]

    RouterDecisionSchema = get_router_schema(agent_ids)

    rules_text = "\n".join([f"- Вызывай '{a.id}', {a.routing_rules}" for a in agents])

    async def router_node(state: VTMState, config: RunnableConfig):
        llm = config["configurable"].get("llm")

        question = last_human_text(state["messages"])
        facts = facts_from_blackboard(state.get("blackboard", []))
        facts_text = "\n".join(facts) if facts else "Пока не собрано ни одного факта."

        system_prompt = SYSTEM_PROMPT.format(
            question=question,
            facts_text=facts_text,
            available_experts=", ".join(agent_ids),
            routing_rules_text=rules_text,
        )

        structured_llm = llm.with_structured_output(
            RouterDecisionSchema,
            method="json_schema",
            strict=True,
        )

        decision = await structured_llm.ainvoke([SystemMessage(content=system_prompt)])

        logger.debug(f"[РОУТЕР] Решение: вызвать {decision.next_agents}")

        current_iter = state.get("iteration_count", 0)
        return {
            "next_agents": decision.next_agents,
            "iteration_count": current_iter + 1,
        }

    return router_node
