"""
On-disk knowledge base: document index and markdown with YAML frontmatter.

The document_id contract (``{folder}_{normalized_stem}``) is the shared key across
the filesystem, the read_document enum, blackboard events, and the sources block.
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
    Read a .md file with YAML frontmatter (a block between ``---``).

    Returns frontmatter fields; the body after the second ``---`` goes into
    ``system_prompt``. Without frontmatter, the entire file becomes ``system_prompt``.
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
            logger.error("YAML parse error in %s: %s", filepath, e)

    return {"system_prompt": content}


def _normalize_stem(stem: str) -> str:
    return stem.lower().replace(" ", "_").replace("-", "_")


def make_document_id(folder: str, stem: str) -> str:
    """Id contract: ``{folder}_{stem}`` with stem normalization (lower, spaces → _)."""
    return f"{folder}_{_normalize_stem(stem)}"


def iter_kb_folders(kb_root: Path) -> Iterator[Path]:
    """First-level KB subfolders in deterministic order."""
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
    Walk the KB: first-level subfolders, ``*.md`` except ``agent.md``.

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
    Build an index from disk without caching.

    Raises:
        ValueError: two files produce the same document_id after normalization.
    """
    kb_root = Path(knowledge_base_dir).resolve()
    index: KbIndex = {}
    for doc_id, path, folder in iter_kb_documents(kb_root):
        if doc_id in index:
            raise ValueError(f"document_id collision: {doc_id!r} — {index[doc_id].path} and {path}")
        index[doc_id] = KbDocument(
            document_id=doc_id,
            path=path,
            folder=folder,
            relpath=path.relative_to(kb_root).as_posix(),
        )
    return index


@lru_cache
def get_kb_index(knowledge_base_dir: str = DEFAULT_KB_DIR) -> KbIndex:
    """Process-lifetime cached index; key is the knowledge-base path."""
    return build_kb_index(knowledge_base_dir)
