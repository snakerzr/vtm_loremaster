"""Tests for formatting the sources section from the blackboard."""

from src.agent.sources import sources_appendix


def _bb(*doc_ids: str) -> list:
    return [
        {
            "type": "expert",
            "expert_id": "clans_expert",
            "events": [
                {"document_id": doc_id, "has_facts": True, "facts": ["x"]} for doc_id in doc_ids
            ],
        }
    ]


def test_empty_blackboard_gives_placeholder(kb_dir):
    appendix = sources_appendix([], kb_dir)
    assert appendix == "_Sources:_ no knowledge-base documents were read for this answer."


def test_document_with_source_becomes_markdown_link(kb_dir):
    appendix = sources_appendix(_bb("clans_brujah"), kb_dir)
    assert appendix.splitlines() == [
        "**Sources:**",
        "- [clans_brujah](https://example.com/brujah)",
    ]


def test_document_without_source_rendered_as_code(kb_dir):
    # unknown_doc is absent from the KB map, so render only its monospace ID
    appendix = sources_appendix(_bb("unknown_doc"), kb_dir)
    assert "- `unknown_doc`" in appendix


def test_no_tool_call_events_do_not_produce_sources(kb_dir):
    blackboard = [
        {
            "type": "expert",
            "expert_id": "clans_expert",
            "events": [{"no_tool_call": True, "has_facts": True, "facts": ["x"]}],
        }
    ]
    appendix = sources_appendix(blackboard, kb_dir)
    assert appendix == "_Sources:_ no knowledge-base documents were read for this answer."
