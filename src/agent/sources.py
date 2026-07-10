"""Сбор источников (document_id) из blackboard для пользовательского ответа."""

from __future__ import annotations

from functools import lru_cache

from src.agent.blackboard import iter_expert_events
from src.agent.knowledge_base import DEFAULT_KB_DIR, get_kb_index, parse_md_frontmatter


def _document_ids_from_blackboard(blackboard: list) -> list[str]:
    """document_id из событий read_document, в порядке обхода blackboard."""
    out: list[str] = []
    for _, ev in iter_expert_events(blackboard):
        if doc_id := ev.get("document_id"):
            out.append(doc_id)
    return out


@lru_cache
def _kb_id_to_source_map(knowledge_base_dir: str = DEFAULT_KB_DIR) -> dict[str, str]:
    """document_id → непустой ``source`` из frontmatter соответствующего .md."""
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
    Для каждого документа из blackboard — значение ``source`` из YAML frontmatter
    соответствующего .md, либо ``None``, если поля нет или файл не в карте.
    """
    id_to_src = _kb_id_to_source_map(knowledge_base_dir)
    return [(doc_id, id_to_src.get(doc_id)) for doc_id in _document_ids_from_blackboard(blackboard)]


def sources_appendix(
    blackboard: list,
    knowledge_base_dir: str = DEFAULT_KB_DIR,
) -> str:
    """
    Хвост ответа со списком источников для склейки с телом сообщения.

    Список через ``-``; без ведущих ``\\n``, чтобы не ломать визуальный разрыв
    после основного текста при отправке в Telegram сырой строкой.
    """
    pairs = sources_from_blackboard(blackboard, knowledge_base_dir)
    if not pairs:
        return "_Источники:_ в этом ответе файлы из базы правил не вызывались."
    lines = ["**Источники:**"]
    for doc_id, src in pairs:
        if src and str(src).strip():
            url = str(src).strip()
            lines.append(f"- [{doc_id}]({url})")
        else:
            lines.append(f"- `{doc_id}`")
    return "\n".join(lines)
