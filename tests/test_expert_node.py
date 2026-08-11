"""
Expert-node integration tests: a fake LLM plus the real document-reading tool,
with load_experts built from a temporary knowledge base.
"""

from langchain_core.messages import HumanMessage
from src.agent.expert_loader import load_experts
from src.agent.nodes.expert import create_expert_node
from tests.conftest import BRUJAH_BODY
from tests.fakes import FakeLLM


def _make_node(kb_dir: str):
    experts = load_experts(kb_dir)
    assert len(experts) == 1
    return create_expert_node(experts[0])


def _state(question: str = "Who are the Brujah?") -> dict:
    return {"messages": [HumanMessage(content=question)], "blackboard": []}


async def test_tool_call_branch_reads_document_and_extracts_facts(kb_dir):
    node = _make_node(kb_dir)
    llm = (
        FakeLLM()
        .queue_tool_calls({"document_id": "clans_brujah"})
        .queue_structured(has_facts=True, facts=["Brujah are a clan of rebels."])
    )

    update = await node(_state(), {"configurable": {"llm": llm}})

    (slice_,) = update["blackboard"]
    assert slice_["type"] == "expert"
    assert slice_["expert_id"] == "clans_expert"
    assert slice_["events"] == [
        {
            "document_id": "clans_brujah",
            "has_facts": True,
            "facts": ["Brujah are a clan of rebels."],
        }
    ]
    # The contents of the actual file reached the fact-extraction prompt
    assert BRUJAH_BODY in llm.prompts[-1]


async def test_no_tool_call_with_text_extracts_facts_from_content(kb_dir):
    node = _make_node(kb_dir)
    llm = (
        FakeLLM()
        .queue_tool_text("Brujah are rebels; this is common knowledge.")
        .queue_structured(has_facts=True, facts=["Brujah are rebels."])
    )

    update = await node(_state(), {"configurable": {"llm": llm}})

    (slice_,) = update["blackboard"]
    assert slice_["events"] == [
        {"no_tool_call": True, "has_facts": True, "facts": ["Brujah are rebels."]}
    ]


async def test_no_tool_call_empty_content_yields_empty_event(kb_dir):
    node = _make_node(kb_dir)
    llm = FakeLLM().queue_tool_text("")

    update = await node(_state(), {"configurable": {"llm": llm}})

    (slice_,) = update["blackboard"]
    assert slice_["events"] == [{"no_tool_call": True, "has_facts": False, "facts": []}]
    # There should be no second LLM call for fact extraction
    assert len(llm.prompts) == 1


async def test_tool_call_without_document_id_is_skipped(kb_dir):
    node = _make_node(kb_dir)
    llm = FakeLLM().queue_tool_calls({})

    update = await node(_state(), {"configurable": {"llm": llm}})

    (slice_,) = update["blackboard"]
    assert slice_["events"] == []


async def test_multiple_tool_calls_produce_event_per_document(kb_dir):
    node = _make_node(kb_dir)
    llm = (
        FakeLLM()
        .queue_tool_calls({"document_id": "clans_brujah"}, {"document_id": "clans_brujah"})
        .queue_structured(has_facts=True, facts=["Fact 1."])
        .queue_structured(has_facts=False)
    )

    update = await node(_state(), {"configurable": {"llm": llm}})

    (slice_,) = update["blackboard"]
    assert len(slice_["events"]) == 2
