"""
Сквозные тесты скомпилированного графа: Router → эксперт → Router → Synthesizer.

LLM фейковая (скриптованные ответы), всё остальное настоящее:
загрузка экспертов, инструмент чтения, редуктор blackboard, условные рёбра.
"""

from langchain_core.messages import HumanMessage
from src.agent.graph import build_vtm_graph
from src.agent.state import reset_blackboard
from tests.fakes import FakeLLM


def _initial_state(question: str) -> dict:
    return {
        "messages": [HumanMessage(content=question)],
        "blackboard": reset_blackboard(),
        "next_agents": [],
        "iteration_count": 0,
    }


async def test_full_loop_router_expert_synthesizer(kb_dir):
    graph = build_vtm_graph(kb_dir)
    llm = (
        FakeLLM()
        # 1. Роутер: зови эксперта по кланам
        .queue_structured(next_agents=["clans_expert"])
        # 2. Эксперт: читает brujah.md и извлекает факт
        .queue_tool_calls({"document_id": "clans_brujah"})
        .queue_structured(has_facts=True, facts=["Брюха — клан бунтарей."])
        # 3. Роутер: фактов достаточно
        .queue_structured(next_agents=[])
        # 4. Синтезатор: финальный ответ
        .queue_chat("Брюха — клан бунтарей и идеалистов.")
    )

    result = await graph.ainvoke(_initial_state("Кто такие Брюха?"), {"configurable": {"llm": llm}})

    assert result["messages"][-1].content == "Брюха — клан бунтарей и идеалистов."
    assert result["iteration_count"] == 2

    (slice_,) = result["blackboard"]
    assert slice_["expert_id"] == "clans_expert"
    assert slice_["events"][0]["facts"] == ["Брюха — клан бунтарей."]

    # Факт эксперта дошёл и до второго вызова роутера, и до синтезатора
    assert "Брюха — клан бунтарей." in llm.prompts[-2]
    assert "Брюха — клан бунтарей." in llm.prompts[-1]


async def test_router_can_go_straight_to_synthesizer(kb_dir):
    graph = build_vtm_graph(kb_dir)
    llm = (
        FakeLLM()
        .queue_structured(next_agents=[])
        .queue_chat("Я могу отвечать только на вопросы по VTM V5.")
    )

    result = await graph.ainvoke(
        _initial_state("Какая погода в Москве?"), {"configurable": {"llm": llm}}
    )

    assert result["messages"][-1].content == "Я могу отвечать только на вопросы по VTM V5."
    assert result["blackboard"] == []
    assert result["iteration_count"] == 1


async def test_hallucinated_expert_id_falls_back_to_synthesizer(kb_dir):
    graph = build_vtm_graph(kb_dir)
    llm = (
        FakeLLM()
        .queue_structured(next_agents=["nonexistent_expert"])
        .queue_chat("В правилах нет точной информации об этом.")
    )

    result = await graph.ainvoke(_initial_state("Вопрос в никуда"), {"configurable": {"llm": llm}})

    assert result["messages"][-1].content == "В правилах нет точной информации об этом."
    assert result["blackboard"] == []
