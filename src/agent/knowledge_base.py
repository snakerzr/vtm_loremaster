"""
База знаний на диске: индекс документов и разбор markdown с YAML frontmatter.

Контракт document_id (``{folder}_{normalized_stem}``) — сквозной ключ между
файловой системой, enum read_document, событиями blackboard и блоком источников.
"""

from __future__ import annotations

import logging
from collections.abc import Iterator
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

from .types import KbDocument

logger = logging.getLogger(__name__)

DEFAULT_KB_DIR = "data/knowledge_base"
AGENT_MD = "agent.md"

KbIndex = dict[str, KbDocument]


def parse_md_frontmatter(filepath: str) -> dict[str, Any]:
    """
    Читает .md с YAML frontmatter (блок между ``---``).

    Возвращает поля frontmatter; тело после второго ``---`` — в ключе ``system_prompt``.
    Без frontmatter весь файл попадает в ``system_prompt``.
    """
    with open(filepath, encoding="utf-8") as f:
        content = f.read()

    if not content.startswith("---"):
        return {"system_prompt": content}

    parts = content.split("---", 2)
    if len(parts) >= 3:
        try:
            frontmatter = yaml.safe_load(parts[1])
            if not isinstance(frontmatter, dict):
                frontmatter = {}

            frontmatter["system_prompt"] = parts[2].strip()
            return frontmatter

        except yaml.YAMLError as e:
            logger.error("Ошибка парсинга YAML в %s: %s", filepath, e)

    return {"system_prompt": content}


def _normalize_stem(stem: str) -> str:
    return stem.lower().replace(" ", "_").replace("-", "_")


def make_document_id(folder: str, stem: str) -> str:
    """Контракт id: ``{папка}_{stem}`` с нормализацией stem (lower, пробелы → _)."""
    return f"{folder}_{_normalize_stem(stem)}"


def iter_kb_folders(kb_root: Path) -> Iterator[Path]:
    """Подпапки первого уровня KB в детерминированном порядке."""
    if not kb_root.is_dir():
        return
    kb_resolved = kb_root.resolve()
    for folder in sorted(kb_resolved.iterdir(), key=lambda p: p.name):
        if folder.is_dir():
            yield folder


def iter_kb_documents(
    kb_root: Path,
) -> Iterator[tuple[str, Path, str]]:
    """
    Обход KB: подпапки первого уровня, ``*.md`` кроме ``agent.md``.

    Yields:
        (document_id, resolved_path, folder_name)
    """
    for folder in iter_kb_folders(kb_root):
        for md_file in sorted(folder.glob("*.md"), key=lambda p: p.name):
            if md_file.name == AGENT_MD:
                continue
            doc_id = make_document_id(folder.name, md_file.stem)
            yield doc_id, md_file.resolve(), folder.name


def build_kb_index(knowledge_base_dir: str | Path) -> KbIndex:
    """
    Собирает индекс с диска без кэша.

    Raises:
        ValueError: два файла дают один document_id после нормализации.
    """
    kb_root = Path(knowledge_base_dir).resolve()
    index: KbIndex = {}
    for doc_id, path, folder in iter_kb_documents(kb_root):
        if doc_id in index:
            raise ValueError(f"document_id collision: {doc_id!r} — {index[doc_id].path} и {path}")
        index[doc_id] = KbDocument(
            document_id=doc_id,
            path=path,
            folder=folder,
            relpath=path.relative_to(kb_root).as_posix(),
        )
    return index


@lru_cache
def get_kb_index(knowledge_base_dir: str = DEFAULT_KB_DIR) -> KbIndex:
    """Кэшированный индекс на время процесса; ключ — путь к knowledge base."""
    return build_kb_index(knowledge_base_dir)
