"""Frozen defaults for the hybrid RAG baseline. Single source of truth for params."""

from __future__ import annotations

from pathlib import Path

# --- Embeddings / reranker ---
EMBEDDING_MODEL = "intfloat/multilingual-e5-small"
RERANKER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
# auto | cuda | cpu  (override with env RAG_TORCH_DEVICE)
TORCH_DEVICE = "auto"

# --- Chunking ---
# Target ~400–600 tokens. At ~4 chars/token for English Markdown, 2000 chars ≈ 500 tokens.
# Overlap ~12.5% keeps header/paragraph continuity across splits.
CHUNK_SIZE_CHARS = 2000
CHUNK_OVERLAP_CHARS = 250

# Markdown headers used for structure-aware splitting (then size-capped).
MARKDOWN_HEADERS = [
    ("#", "h1"),
    ("##", "h2"),
    ("###", "h3"),
]

# --- Retrieval ---
DENSE_TOP_K = 20
BM25_TOP_K = 20
RRF_K = 60  # standard RRF constant
FINAL_TOP_K = 6

# --- Persistence ---
INDEX_DIR = Path("data/eval/rag_index")
COLLECTION_NAME = "vtm_hybrid_rag"
BM25_SIDECAR_NAME = "bm25_corpus.json"
META_FILE_NAME = "index_meta.json"

# --- KB ---
KB_DIR = "data/knowledge_base"
