"""
Thin Langfuse runner for the hybrid RAG baseline.

Install dependencies:
  uv sync --extra rag --extra cu130
  # or CPU: uv sync --extra rag --extra cpu

Run:
  uv run --extra rag --extra cu130 python -m src.eval.run_rag_experiment

Rebuild the persisted index:
  set RAG_FORCE_REBUILD=1  (or pass force_rebuild via env below)
"""

from __future__ import annotations

import asyncio
import logging
import os
from datetime import datetime

from langchain_openai import ChatOpenAI
from langfuse import Langfuse
from src.config import config
from src.eval.fact_coverage import (
    JUDGE_LLM_KWARGS,
    JUDGE_PROMPT_VERSION,
    fact_coverage_micro_run_evaluator,
    make_fact_coverage_evaluator,
)
from src.eval.rag import build_pipeline
from src.eval.rag import config as rag_config

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

DATASET = "vtm_loremaster_eval"
CONCURRENCY = 2


async def main(langfuse: Langfuse) -> None:
    force_rebuild = os.environ.get("RAG_FORCE_REBUILD", "").strip() in {"1", "true", "True"}
    pipeline = build_pipeline(force_rebuild=force_rebuild)
    logger.info(
        "RAG pipeline ready: %d chunks, index=%s, force_rebuild=%s",
        pipeline.index.n_chunks,
        pipeline.index.index_dir,
        force_rebuild,
    )

    dataset = langfuse.get_dataset(DATASET)
    judge_llm = ChatOpenAI(**JUDGE_LLM_KWARGS)
    fact_coverage_evaluator = make_fact_coverage_evaluator(judge_llm)

    async def agent_task(*, item, **kwargs) -> str:
        logger.info("[%s] RAG: %s...", item.id, item.input[:60])
        answer = await pipeline.answer(item.input)
        logger.info("[%s] response: %d chars", item.id, len(answer))
        return answer

    result = dataset.run_experiment(
        name="VTM Hybrid RAG Baseline",
        run_name=f"rag-hybrid-{datetime.now().strftime('%y%m%d-%H%M%S')}",
        description=("Hybrid RAG: E5 dense + BM25 → RRF → cross-encoder rerank → ChatOpenAI"),
        task=agent_task,
        evaluators=[fact_coverage_evaluator],
        composite_evaluator=None,
        run_evaluators=[fact_coverage_micro_run_evaluator],
        max_concurrency=CONCURRENCY,
        metadata={
            "model": config.LLM_MODEL,
            "approach": "hybrid_e5_bm25_rerank",
            "embedding_model": rag_config.EMBEDDING_MODEL,
            "reranker_model": rag_config.RERANKER_MODEL,
            "chunk_size_chars": rag_config.CHUNK_SIZE_CHARS,
            "chunk_overlap_chars": rag_config.CHUNK_OVERLAP_CHARS,
            "dense_top_k": rag_config.DENSE_TOP_K,
            "bm25_top_k": rag_config.BM25_TOP_K,
            "rrf_k": rag_config.RRF_K,
            "final_top_k": rag_config.FINAL_TOP_K,
            "collection_name": rag_config.COLLECTION_NAME,
            "index_dir": str(rag_config.INDEX_DIR),
            "judge_model": JUDGE_LLM_KWARGS["model"],
            "judge_temperature": JUDGE_LLM_KWARGS["temperature"],
            "judge_prompt_version": JUDGE_PROMPT_VERSION,
        },
    )
    try:
        print(result.format())
    except UnicodeEncodeError:
        # Windows consoles (cp1252) choke on Langfuse emoji in result.format().
        import sys

        sys.stdout.buffer.write(result.format().encode("utf-8", errors="replace") + b"\n")


if __name__ == "__main__":
    langfuse = Langfuse(
        public_key=config.LANGFUSE_PUBLIC_KEY.get_secret_value(),
        secret_key=config.LANGFUSE_SECRET_KEY.get_secret_value(),
        base_url=config.LANGFUSE_BASE_URL.strip(),
    )
    try:
        asyncio.run(main(langfuse))
    finally:
        langfuse.shutdown()
