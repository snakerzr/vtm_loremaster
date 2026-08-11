"""Build and load a hybrid index: persisted Chroma (dense) + BM25 corpus sidecar."""

from __future__ import annotations

import json
import logging
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from langchain_chroma import Chroma
from langchain_core.documents import Document
from rank_bm25 import BM25Okapi
from src.eval.rag import config as rag_config
from src.eval.rag.chunking import load_and_chunk_kb
from src.eval.rag.embeddings import E5Embeddings

logger = logging.getLogger(__name__)


def _tokenize(text: str) -> list[str]:
    """Simple whitespace + lower tokenizer adequate for English V5 Markdown."""
    return text.lower().split()


@dataclass
class HybridIndex:
    """In-memory handle to dense Chroma store and sparse BM25 over the same chunks."""

    vectorstore: Chroma
    bm25: BM25Okapi
    bm25_docs: list[Document]
    index_dir: Path
    embeddings: E5Embeddings

    @property
    def n_chunks(self) -> int:
        return len(self.bm25_docs)


def _chroma_dir(index_dir: Path) -> Path:
    return index_dir / "chroma"


def _bm25_path(index_dir: Path) -> Path:
    return index_dir / rag_config.BM25_SIDECAR_NAME


def _meta_path(index_dir: Path) -> Path:
    return index_dir / rag_config.META_FILE_NAME


def _index_exists(index_dir: Path) -> bool:
    return (
        _chroma_dir(index_dir).is_dir()
        and _bm25_path(index_dir).is_file()
        and _meta_path(index_dir).is_file()
    )


def _save_bm25_sidecar(index_dir: Path, chunks: list[Document]) -> None:
    payload = [{"page_content": c.page_content, "metadata": c.metadata} for c in chunks]
    _bm25_path(index_dir).write_text(
        json.dumps(payload, ensure_ascii=False),
        encoding="utf-8",
    )


def _load_bm25_sidecar(index_dir: Path) -> tuple[BM25Okapi, list[Document]]:
    raw: list[dict[str, Any]] = json.loads(_bm25_path(index_dir).read_text(encoding="utf-8"))
    docs = [
        Document(page_content=item["page_content"], metadata=item.get("metadata") or {})
        for item in raw
    ]
    tokenized = [_tokenize(d.page_content) for d in docs]
    return BM25Okapi(tokenized), docs


def _write_meta(index_dir: Path, *, n_chunks: int, kb_dir: str) -> None:
    meta = {
        "embedding_model": rag_config.EMBEDDING_MODEL,
        "collection_name": rag_config.COLLECTION_NAME,
        "chunk_size_chars": rag_config.CHUNK_SIZE_CHARS,
        "chunk_overlap_chars": rag_config.CHUNK_OVERLAP_CHARS,
        "n_chunks": n_chunks,
        "kb_dir": kb_dir,
    }
    _meta_path(index_dir).write_text(json.dumps(meta, indent=2), encoding="utf-8")


def build_index(
    kb_dir: str | Path = rag_config.KB_DIR,
    index_dir: str | Path = rag_config.INDEX_DIR,
    *,
    force_rebuild: bool = False,
) -> HybridIndex:
    """
    Build a hybrid index, or load an existing one when present.

    Idempotent: if ``index_dir`` already has Chroma + BM25 sidecar and
    ``force_rebuild`` is False, delegates to ``load_index``.
    """
    index_path = Path(index_dir)
    if not force_rebuild and _index_exists(index_path):
        logger.info("Index exists at %s; loading (force_rebuild=False)", index_path)
        return load_index(index_path)

    if force_rebuild and index_path.exists():
        logger.info("force_rebuild=True; removing %s", index_path)
        shutil.rmtree(index_path)

    index_path.mkdir(parents=True, exist_ok=True)
    chroma_path = _chroma_dir(index_path)
    chroma_path.mkdir(parents=True, exist_ok=True)

    chunks = load_and_chunk_kb(kb_dir)
    if not chunks:
        raise ValueError(f"No chunks produced from KB at {kb_dir}")

    embeddings = E5Embeddings()
    logger.info("Embedding %d chunks into Chroma at %s", len(chunks), chroma_path)
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=rag_config.COLLECTION_NAME,
        persist_directory=str(chroma_path),
    )

    tokenized = [_tokenize(c.page_content) for c in chunks]
    bm25 = BM25Okapi(tokenized)
    _save_bm25_sidecar(index_path, chunks)
    _write_meta(index_path, n_chunks=len(chunks), kb_dir=str(kb_dir))
    logger.info("Hybrid index built: %d chunks → %s", len(chunks), index_path)

    return HybridIndex(
        vectorstore=vectorstore,
        bm25=bm25,
        bm25_docs=chunks,
        index_dir=index_path,
        embeddings=embeddings,
    )


def load_index(index_dir: str | Path = rag_config.INDEX_DIR) -> HybridIndex:
    """Load a previously persisted hybrid index."""
    index_path = Path(index_dir)
    if not _index_exists(index_path):
        raise FileNotFoundError(
            f"Incomplete RAG index under {index_path}; run build_index(..., force_rebuild=True)"
        )

    embeddings = E5Embeddings()
    vectorstore = Chroma(
        collection_name=rag_config.COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(_chroma_dir(index_path)),
    )
    bm25, docs = _load_bm25_sidecar(index_path)
    logger.info("Loaded hybrid index from %s (%d chunks)", index_path, len(docs))
    return HybridIndex(
        vectorstore=vectorstore,
        bm25=bm25,
        bm25_docs=docs,
        index_dir=index_path,
        embeddings=embeddings,
    )
