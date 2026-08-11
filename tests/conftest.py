from pathlib import Path

import pytest

BRUJAH_BODY = "# Brujah\nBrujah are a clan of rebels and idealists."

AGENT_MD = """---
agent_id: clans_expert
display_name: Clans Expert
description: Knows everything about VTM V5 clans
routing_rules: if the question concerns clans, their Banes, or Compulsions
---
You are an expert on Vampire: The Masquerade V5 clans."""


@pytest.fixture
def kb_dir(tmp_path: Path) -> str:
    """Minimal knowledge base: one clans folder with agent.md and one document."""
    clans = tmp_path / "kb" / "clans"
    clans.mkdir(parents=True)
    (clans / "agent.md").write_text(AGENT_MD, encoding="utf-8")
    (clans / "brujah.md").write_text(
        f"---\nsource: https://example.com/brujah\n---\n{BRUJAH_BODY}",
        encoding="utf-8",
    )
    return str(tmp_path / "kb")
