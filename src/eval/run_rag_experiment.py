"""
RAG baseline: the same Langfuse dataset, with responses generated through
retrieval and a single LLM call.

Install dependencies:
  uv sync --extra rag

Run:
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
from langchain_openai import ChatOpenAI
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
    "model": config.LLM_MODEL,
    "base_url": config.LLM_BASE_URL,
    "api_key": config.OPENAI_API_KEY.get_secret_value(),
    "temperature": config.LLM_TEMPERATURE,
}

RAG_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an expert on the rules of Vampire: The Masquerade V5. "
            "Answer using only the context from the knowledge base. "
            "If the available information is insufficient, say so explicitly. "
            "Answer in English.",
        ),
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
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
    logger.info("Indexing KB: %d files → %d chunks", len(raw_docs), len(chunks))

    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    return Chroma.from_documents(chunks, embeddings, collection_name="vtm_rag_eval")


async def rag_answer(llm, retriever, question: str) -> str:
    docs = await retriever.ainvoke(question)
    context = "\n\n---\n\n".join(doc.page_content for doc in docs)
    chain = RAG_PROMPT | llm
    response = await chain.ainvoke({"context": context, "question": question})
    return str(response.content)


async def main(langfuse: Langfuse) -> None:
    vectorstore = build_vector_store(KB_DIR)
    retriever = vectorstore.as_retriever(search_kwargs={"k": TOP_K})
    dataset = langfuse.get_dataset(DATASET)

    llm = ChatOpenAI(**LLM_KWARGS)
    judge_llm = ChatOpenAI(**JUDGE_LLM_KWARGS)
    fact_coverage_evaluator = make_fact_coverage_evaluator(judge_llm)

    async def agent_task(*, item, **kwargs) -> str:
        logger.info("[%s] RAG: %s...", item.id, item.input[:60])
        answer = await rag_answer(llm, retriever, item.input)
        logger.info("[%s] response: %d chars", item.id, len(answer))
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
