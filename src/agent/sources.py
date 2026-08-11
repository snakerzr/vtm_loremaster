"""Collect sources (document_id) from the blackboard for the user-facing reply."""

from __future__ import annotations

from functools import lru_cache

from src.agent.blackboard import iter_expert_events
from src.agent.knowledge_base import DEFAULT_KB_DIR, get_kb_index, parse_md_frontmatter


def _document_ids_from_blackboard(blackboard: list) -> list[str]:
    """document_id values from read_document events, in blackboard walk order."""
    out: list[str] = []
    for _, ev in iter_expert_events(blackboard):
        if doc_id := ev.get("document_id"):
            out.append(doc_id)
    return out


@lru_cache
def _kb_id_to_source_map(knowledge_base_dir: str = DEFAULT_KB_DIR) -> dict[str, str]:
    """document_id → non-empty ``source`` from the matching .md frontmatter."""
    out: dict[str, str] = {}
    for doc in get_kb_index(knowledge_base_dir).values():
        meta = parse_md_frontmatter(str(doc.path))
        src = meta.get("source")
        if isinstance(src, str) and src.strip():
            out[doc.document_id] = src.strip()
    return out


def sources_from_blackboard(
    blackboard: list,
    knowledge_base_dir: str = DEFAULT_KB_DIR,
) -> list[tuple[str, str | None]]:
    """
    For each document on the blackboard — the ``source`` value from that .md
    file's YAML frontmatter, or ``None`` if the field is missing or unknown.
    """
    id_to_src = _kb_id_to_source_map(knowledge_base_dir)
    return [(doc_id, id_to_src.get(doc_id)) for doc_id in _document_ids_from_blackboard(blackboard)]


def sources_appendix(
    blackboard: list,
    knowledge_base_dir: str = DEFAULT_KB_DIR,
) -> str:
    """
    Reply footer with the sources list, for appending to the message body.

    Use ``-`` list markers; no leading ``\\n``, so the visual break after the
    main text stays intact when Telegram receives the raw string.
    """
    pairs = sources_from_blackboard(blackboard, knowledge_base_dir)
    if not pairs:
        return "_Sources:_ no knowledge-base documents were read for this answer."
    lines = ["**Sources:**"]
    for doc_id, src in pairs:
        if src and str(src).strip():
            url = str(src).strip()
            lines.append(f"- [{doc_id}]({url})")
        else:
            lines.append(f"- `{doc_id}`")
    return "\n".join(lines)
