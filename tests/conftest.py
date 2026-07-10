from pathlib import Path

import pytest

BRUJAH_BODY = "# Brujah\nБрюха — клан бунтарей и идеалистов."

AGENT_MD = """---
agent_id: clans_expert
display_name: Эксперт по кланам
description: Знает всё о кланах VTM V5
routing_rules: если вопрос касается кланов, их проклятий или компульсий
---
Ты эксперт по кланам Vampire: The Masquerade V5."""


@pytest.fixture
def kb_dir(tmp_path: Path) -> str:
    """Минимальная база знаний: одна папка clans с agent.md и одним документом."""
    clans = tmp_path / "kb" / "clans"
    clans.mkdir(parents=True)
    (clans / "agent.md").write_text(AGENT_MD, encoding="utf-8")
    (clans / "brujah.md").write_text(
        f"---\nsource: https://example.com/brujah\n---\n{BRUJAH_BODY}",
        encoding="utf-8",
    )
    return str(tmp_path / "kb")
