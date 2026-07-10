from pathlib import Path

import pytest
from src.agent.expert_loader import load_experts
from src.agent.knowledge_base import build_kb_index, make_document_id
from src.agent.sources import sources_from_blackboard


def test_make_document_id_normalizes_stem():
    assert make_document_id("clans", "Bru-Jah") == "clans_bru_jah"
    assert make_document_id("mechanics", "Rouse Check") == "mechanics_rouse_check"


def test_index_keys_match_load_experts_tool_enum(tmp_path: Path):
    kb = tmp_path / "kb"
    clans = kb / "clans"
    clans.mkdir(parents=True)
    (clans / "agent.md").write_text("---\nagent_id: clans_expert\n---\n", encoding="utf-8")
    (clans / "Bru-Jah.md").write_text("# Brujah\n", encoding="utf-8")

    index = build_kb_index(kb)
    assert "clans_bru_jah" in index

    agents = load_experts(str(kb))
    assert len(agents) == 1
    tool_ids = set(
        agents[0].tool.args_schema.model_json_schema()["properties"]["document_id"]["enum"]
    )
    assert tool_ids == set(index.keys())


def test_sources_resolve_document_id_from_blackboard(tmp_path: Path):
    kb = tmp_path / "kb"
    clans = kb / "clans"
    clans.mkdir(parents=True)
    (clans / "agent.md").write_text("---\nagent_id: x\n---\n", encoding="utf-8")
    (clans / "brujah.md").write_text(
        "---\nsource: https://example.com/brujah\n---\n# Brujah\n",
        encoding="utf-8",
    )

    blackboard = [
        {
            "type": "expert",
            "expert_id": "clans_expert",
            "events": [{"document_id": "clans_brujah", "has_facts": True, "facts": ["x"]}],
        }
    ]
    pairs = sources_from_blackboard(blackboard, str(kb))
    assert pairs == [("clans_brujah", "https://example.com/brujah")]


def test_build_kb_index_raises_on_document_id_collision(tmp_path: Path):
    kb = tmp_path / "kb"
    clans = kb / "clans"
    clans.mkdir(parents=True)
    (clans / "Bru-Jah.md").write_text("# a\n", encoding="utf-8")
    (clans / "Bru_Jah.md").write_text("# b\n", encoding="utf-8")

    with pytest.raises(ValueError, match="document_id collision"):
        build_kb_index(kb)


def test_build_kb_index_keys_are_deterministic(tmp_path: Path):
    kb = tmp_path / "kb"
    for folder_name, stems in (
        ("mechanics", ("Zebra.md", "Alpha.md")),
        ("clans", ("brujah.md",)),
    ):
        folder = kb / folder_name
        folder.mkdir(parents=True)
        for stem in stems:
            (folder / stem).write_text(f"# {stem}\n", encoding="utf-8")

    keys = list(build_kb_index(kb).keys())
    assert keys == sorted(keys)
    assert keys == ["clans_brujah", "mechanics_alpha", "mechanics_zebra"]
