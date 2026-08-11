"""RAG generation: context formatting + ChatOpenAI completion."""

from __future__ import annotations

import logging

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from src.config import config
from src.eval.rag import config as rag_config
from src.eval.rag.index import HybridIndex, build_index
from src.eval.rag.retrieve import HybridRetriever
from src.telemetry.openrouter_langfuse_callback import OpenRouterLangfuseCallbackHandler

logger = logging.getLogger(__name__)

RAG_SYSTEM_PROMPT = (
    "You are an expert on the rules and lore of Vampire: The Masquerade V5. "
    "Answer using only the provided context from the knowledge base. "
    "If the available information is insufficient, say so explicitly. "
    "If the question clearly concerns the real world or topics unrelated to "
    "Vampire: The Masquerade V5, refuse briefly: "
    '"I can only answer questions about Vampire: The Masquerade V5 lore and rules." '
    "Answer in English."
)

RAG_PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", RAG_SYSTEM_PROMPT),
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
    ]
)


def _format_context(docs) -> str:
    blocks: list[str] = []
    for doc in docs:
        doc_id = doc.metadata.get("document_id", "unknown")
        title = doc.metadata.get("title")
        header = f"[{doc_id}]" + (f" {title}" if title else "")
        blocks.append(f"{header}\n{doc.page_content}")
    return "\n\n---\n\n".join(blocks)


class RagPipeline:
    """End-to-end hybrid RAG: retrieve → rerank → generate."""

    def __init__(
        self,
        index: HybridIndex,
        *,
        retriever: HybridRetriever | None = None,
        llm: ChatOpenAI | None = None,
    ) -> None:
        self.index = index
        self.retriever = retriever or HybridRetriever(index)
        self.llm = llm or ChatOpenAI(
            model=config.LLM_MODEL,
            base_url=config.LLM_BASE_URL,
            api_key=config.OPENAI_API_KEY.get_secret_value(),
            temperature=config.LLM_TEMPERATURE,
        )

    async def answer(self, question: str) -> str:
        result = self.retriever.retrieve(question, with_timings=True)
        context = _format_context(result.documents)
        if not context.strip():
            return (
                "I could not find relevant information in the knowledge base "
                "to answer this question."
            )
        # Same cost callback as AgentRunner: OpenRouter usage → Langfuse cost_details.
        langfuse_cb = OpenRouterLangfuseCallbackHandler()
        chain = RAG_PROMPT | self.llm
        response = await chain.ainvoke(
            {"context": context, "question": question},
            config={"callbacks": [langfuse_cb]},
        )
        text = str(response.content).strip()
        logger.debug(
            "RAG answer: %d chars (retrieve=%.0fms rerank=%.0fms)",
            len(text),
            result.retrieve_ms or 0.0,
            result.rerank_ms or 0.0,
        )
        return text


def build_pipeline(
    *,
    kb_dir: str = rag_config.KB_DIR,
    index_dir=rag_config.INDEX_DIR,
    force_rebuild: bool = False,
) -> RagPipeline:
    """Build or load the hybrid index and return a ready RagPipeline."""
    index = build_index(kb_dir, index_dir, force_rebuild=force_rebuild)
    return RagPipeline(index)
