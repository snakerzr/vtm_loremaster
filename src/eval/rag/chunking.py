"""Load KB markdown and split into chunks with structure-aware metadata.

Uses LangChain ``MarkdownHeaderTextSplitter`` so section headers stay attached as
metadata, then ``RecursiveCharacterTextSplitter`` to cap chunk size. Preferable
to a raw character Recursive splitter alone because header paths survive into
retrieval context.
"""

from __future__ import annotations

import logging
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from src.agent.knowledge_base import get_kb_index
from src.eval.rag import config as rag_config

logger = logging.getLogger(__name__)


def load_kb_documents(kb_dir: str | Path = rag_config.KB_DIR) -> list[Document]:
    """Load all indexed KB files as LangChain Documents with required metadata."""
    kb_index = get_kb_index(str(kb_dir))
    docs: list[Document] = []
    for meta in kb_index.values():
        text = meta.path.read_text(encoding="utf-8")
        docs.append(
            Document(
                page_content=text,
                metadata={
                    "document_id": meta.document_id,
                    "domain": meta.folder,
                    "source": meta.relpath,
                    "relpath": meta.relpath,
                },
            )
        )
    logger.info("Loaded %d KB documents from %s", len(docs), kb_dir)
    return docs


def _header_path(metadata: dict) -> str:
    parts = [metadata[k] for k in ("h1", "h2", "h3") if metadata.get(k)]
    return " > ".join(parts)


def chunk_documents(
    documents: list[Document],
    *,
    chunk_size: int = rag_config.CHUNK_SIZE_CHARS,
    chunk_overlap: int = rag_config.CHUNK_OVERLAP_CHARS,
) -> list[Document]:
    """Split documents by Markdown headers, then by character size with overlap."""
    header_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=rag_config.MARKDOWN_HEADERS,
        strip_headers=False,
    )
    size_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    chunks: list[Document] = []
    for doc in documents:
        base_meta = dict(doc.metadata)
        try:
            sections = header_splitter.split_text(doc.page_content)
        except Exception:
            logger.warning(
                "MarkdownHeaderTextSplitter failed for %s; falling back to size split",
                base_meta.get("document_id"),
            )
            sections = [Document(page_content=doc.page_content, metadata={})]

        sized = size_splitter.split_documents(sections)
        for i, chunk in enumerate(sized):
            meta = {**base_meta, **chunk.metadata}
            title = _header_path(meta)
            if title:
                meta["title"] = title
            meta["chunk_index"] = i
            # Chroma metadata values must be scalars; drop nested leftovers if any
            clean = {k: v for k, v in meta.items() if isinstance(v, str | int | float | bool)}
            chunks.append(Document(page_content=chunk.page_content, metadata=clean))

    logger.info(
        "Chunked %d documents → %d chunks (size=%d, overlap=%d)",
        len(documents),
        len(chunks),
        chunk_size,
        chunk_overlap,
    )
    return chunks


def load_and_chunk_kb(kb_dir: str | Path = rag_config.KB_DIR) -> list[Document]:
    """Convenience: load KB and return chunks."""
    return chunk_documents(load_kb_documents(kb_dir))
