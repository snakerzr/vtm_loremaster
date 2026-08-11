"""Hybrid retrieval: dense + BM25 → RRF fusion → cross-encoder rerank."""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass

from langchain_core.documents import Document
from sentence_transformers import CrossEncoder
from src.eval.rag import config as rag_config
from src.eval.rag.device import resolve_torch_device
from src.eval.rag.index import HybridIndex

logger = logging.getLogger(__name__)


@dataclass
class RetrievalResult:
    documents: list[Document]
    retrieve_ms: float | None = None
    rerank_ms: float | None = None


def _doc_key(doc: Document) -> str:
    """Stable identity for fusion across retrievers (content + document_id)."""
    doc_id = str(doc.metadata.get("document_id", ""))
    chunk_idx = str(doc.metadata.get("chunk_index", ""))
    return f"{doc_id}::{chunk_idx}::{hash(doc.page_content)}"


def reciprocal_rank_fusion(
    ranked_lists: list[list[Document]],
    *,
    k: int = rag_config.RRF_K,
) -> list[Document]:
    """Merge ranked document lists with Reciprocal Rank Fusion."""
    scores: dict[str, float] = {}
    reps: dict[str, Document] = {}
    for docs in ranked_lists:
        for rank, doc in enumerate(docs, start=1):
            key = _doc_key(doc)
            scores[key] = scores.get(key, 0.0) + 1.0 / (k + rank)
            reps.setdefault(key, doc)
    ordered = sorted(scores.keys(), key=lambda key: scores[key], reverse=True)
    return [reps[key] for key in ordered]


def _dense_retrieve(index: HybridIndex, query: str, top_k: int) -> list[Document]:
    return index.vectorstore.similarity_search(query, k=top_k)


def _bm25_retrieve(index: HybridIndex, query: str, top_k: int) -> list[Document]:
    tokens = query.lower().split()
    if not tokens or not index.bm25_docs:
        return []
    scores = index.bm25.get_scores(tokens)
    # argsort descending without numpy dependency
    ranked_idx = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    return [index.bm25_docs[i] for i in ranked_idx[:top_k] if scores[i] > 0]


class HybridRetriever:
    """Dense + BM25 candidates, RRF merge, then cross-encoder rerank to FINAL_TOP_K."""

    def __init__(
        self,
        index: HybridIndex,
        *,
        dense_top_k: int = rag_config.DENSE_TOP_K,
        bm25_top_k: int = rag_config.BM25_TOP_K,
        final_top_k: int = rag_config.FINAL_TOP_K,
        rrf_k: int = rag_config.RRF_K,
        reranker_model: str = rag_config.RERANKER_MODEL,
    ) -> None:
        self.index = index
        self.dense_top_k = dense_top_k
        self.bm25_top_k = bm25_top_k
        self.final_top_k = final_top_k
        self.rrf_k = rrf_k
        self.reranker_model = reranker_model
        self.device = resolve_torch_device(rag_config.TORCH_DEVICE)
        self._reranker: CrossEncoder | None = None

    def _get_reranker(self) -> CrossEncoder:
        if self._reranker is None:
            logger.info("Loading cross-encoder %s on %s", self.reranker_model, self.device)
            self._reranker = CrossEncoder(self.reranker_model, device=self.device)
        return self._reranker

    def retrieve(self, query: str, *, with_timings: bool = False) -> RetrievalResult:
        t0 = time.perf_counter()
        dense_docs = _dense_retrieve(self.index, query, self.dense_top_k)
        bm25_docs = _bm25_retrieve(self.index, query, self.bm25_top_k)
        fused = reciprocal_rank_fusion([dense_docs, bm25_docs], k=self.rrf_k)
        retrieve_ms = (time.perf_counter() - t0) * 1000.0

        if not fused:
            return RetrievalResult(
                documents=[],
                retrieve_ms=retrieve_ms if with_timings else None,
                rerank_ms=0.0 if with_timings else None,
            )

        # Cap candidates before expensive cross-encoder scoring
        candidates = fused[: max(self.dense_top_k, self.bm25_top_k)]
        t1 = time.perf_counter()
        reranker = self._get_reranker()
        pairs = [(query, doc.page_content) for doc in candidates]
        scores = reranker.predict(pairs)
        ranked = sorted(
            zip(candidates, scores, strict=True),
            key=lambda item: float(item[1]),
            reverse=True,
        )
        top_docs = [doc for doc, _ in ranked[: self.final_top_k]]
        rerank_ms = (time.perf_counter() - t1) * 1000.0

        return RetrievalResult(
            documents=top_docs,
            retrieve_ms=retrieve_ms if with_timings else None,
            rerank_ms=rerank_ms if with_timings else None,
        )
