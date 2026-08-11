"""
End-to-end tests of the compiled graph: Router → expert → Router → Synthesizer.

The LLM is fake (scripted responses), while everything else is real:
expert loading, the reading tool, the blackboard reducer, and conditional edges.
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
        # 1. Router: call the clans expert
        .queue_structured(next_agents=["clans_expert"])
        # 2. Expert: read brujah.md and extract a fact
        .queue_tool_calls({"document_id": "clans_brujah"})
        .queue_structured(has_facts=True, facts=["Brujah are a clan of rebels."])
        # 3. Router: enough facts have been gathered
        .queue_structured(next_agents=[])
        # 4. Synthesizer: produce the final answer
        .queue_chat("Brujah are a clan of rebels and idealists.")
    )

    result = await graph.ainvoke(
        _initial_state("Who are the Brujah?"), {"configurable": {"llm": llm}}
    )

    assert result["messages"][-1].content == "Brujah are a clan of rebels and idealists."
    assert result["iteration_count"] == 2

    (slice_,) = result["blackboard"]
    assert slice_["expert_id"] == "clans_expert"
    assert slice_["events"][0]["facts"] == ["Brujah are a clan of rebels."]

    # The expert fact reached both the second router call and the synthesizer
    assert "Brujah are a clan of rebels." in llm.prompts[-2]
    assert "Brujah are a clan of rebels." in llm.prompts[-1]


async def test_router_can_go_straight_to_synthesizer(kb_dir):
    graph = build_vtm_graph(kb_dir)
    llm = (
        FakeLLM()
        .queue_structured(next_agents=[])
        .queue_chat("I can only answer questions about Vampire: The Masquerade V5 lore and rules.")
    )

    result = await graph.ainvoke(
        _initial_state("What is the weather in London?"), {"configurable": {"llm": llm}}
    )

    assert (
        result["messages"][-1].content
        == "I can only answer questions about Vampire: The Masquerade V5 lore and rules."
    )
    assert result["blackboard"] == []
    assert result["iteration_count"] == 1


async def test_hallucinated_expert_id_falls_back_to_synthesizer(kb_dir):
    graph = build_vtm_graph(kb_dir)
    llm = (
        FakeLLM()
        .queue_structured(next_agents=["nonexistent_expert"])
        .queue_chat("The rules provide no exact information about this.")
    )

    result = await graph.ainvoke(
        _initial_state("A question with no answer"), {"configurable": {"llm": llm}}
    )

    assert result["messages"][-1].content == "The rules provide no exact information about this."
    assert result["blackboard"] == []
