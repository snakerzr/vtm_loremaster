"""
RAG-бейзлайн: тот же датасет Langfuse, но ответ через retrieval + один вызов LLM.

Установка зависимостей:
  uv sync --extra rag

Запуск:
  uv run --extra rag python -m src.eval.run_rag_experiment
"""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langfuse import Langfuse
from src.agent.knowledge_base import get_kb_index
from src.config import config
from src.eval.fact_coverage import (
    JUDGE_LLM_KWARGS,
    JUDGE_PROMPT_VERSION,
    fact_coverage_micro_run_evaluator,
    make_fact_coverage_evaluator,
)
from src.services.llm_factory import get_llm_client

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

DATASET = "vtm_loremaster_eval_v2"
CONCURRENCY = 2
KB_DIR = "data/knowledge_base"
TOP_K = 6
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
EMBEDDING_MODEL = "intfloat/multilingual-e5-small"

LLM_KWARGS = {
    "model": "google/gemini-3.1-flash-lite-preview",
    "base_url": "https://openrouter.ai/api/v1",
    "api_key": config.OPENROUTER_API_KEY.get_secret_value(),
}

RAG_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Ты эксперт по правилам Vampire: The Masquerade V5. "
            "Отвечай только на основе контекста из базы знаний. "
            "Если данных недостаточно — скажи об этом прямо. "
            "Отвечай на русском языке.",
        ),
        ("human", "Контекст:\n{context}\n\nВопрос: {question}"),
    ]
)


def build_vector_store(kb_dir: str) -> Chroma:
    kb_index = get_kb_index(kb_dir)
    raw_docs = [
        Document(
            page_content=meta.path.read_text(encoding="utf-8"),
            metadata={"document_id": meta.document_id, "source": meta.relpath},
        )
        for meta in kb_index.values()
    ]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    chunks = splitter.split_documents(raw_docs)
    logger.info("Индексация KB: %d файлов → %d чанков", len(raw_docs), len(chunks))

    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    return Chroma.from_documents(chunks, embeddings, collection_name="vtm_rag_eval")


async def rag_answer(llm, retriever, question: str) -> str:
    docs = await retriever.ainvoke(question)
    context = "\n\n---\n\n".join(doc.page_content for doc in docs)
    chain = RAG_PROMPT | llm
    response = await chain.ainvoke({"context": context, "question": question})
    return str(response.content)


def _is_event_loop_closed_error(exc: BaseException) -> bool:
    return isinstance(exc, RuntimeError) and "Event loop is closed" in str(exc)


async def main(langfuse: Langfuse) -> None:
    result = None
    vectorstore = build_vector_store(KB_DIR)
    retriever = vectorstore.as_retriever(search_kwargs={"k": TOP_K})
    dataset = langfuse.get_dataset(DATASET)

    try:
        async with (
            get_llm_client(**LLM_KWARGS) as llm,
            get_llm_client(**JUDGE_LLM_KWARGS) as judge_llm,
        ):
            fact_coverage_evaluator = make_fact_coverage_evaluator(judge_llm)

            async def agent_task(*, item, **kwargs) -> str:
                logger.info("[%s] RAG: %s...", item.id, item.input[:60])
                answer = await rag_answer(llm, retriever, item.input)
                logger.info("[%s] ответ: %d симв.", item.id, len(answer))
                return answer

            result = dataset.run_experiment(
                name="VTM RAG Baseline",
                run_name=f"rag-{datetime.now().strftime('%y%m%d-%H%M%S')}",
                description="Classic RAG: Chroma + multilingual-e5 + top-k retrieval",
                task=agent_task,
                evaluators=[fact_coverage_evaluator],
                composite_evaluator=None,
                run_evaluators=[fact_coverage_micro_run_evaluator],
                max_concurrency=CONCURRENCY,
                metadata={
                    "model": llm.model_name,
                    "approach": "rag",
                    "top_k": TOP_K,
                    "chunk_size": CHUNK_SIZE,
                    "embedding_model": EMBEDDING_MODEL,
                    "judge_model": JUDGE_LLM_KWARGS["model"],
                    "judge_temperature": JUDGE_LLM_KWARGS["temperature"],
                    "judge_prompt_version": JUDGE_PROMPT_VERSION,
                },
            )
    except RuntimeError as exc:
        if not _is_event_loop_closed_error(exc):
            raise
        logger.warning("Игнорируем ошибку cleanup httpx после эксперимента: %s", exc)

    if result is not None:
        print(result.format())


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
