"""E5-aware embedding wrapper that always applies passage:/query: prefixes."""

from __future__ import annotations

from langchain_core.embeddings import Embeddings
from langchain_huggingface import HuggingFaceEmbeddings
from src.eval.rag import config as rag_config
from src.eval.rag.device import resolve_torch_device


class E5Embeddings(Embeddings):
    """
    Wrapper around HuggingFaceEmbeddings for intfloat/multilingual-e5-*.

    Callers never pass raw text: ``embed_documents`` prefixes ``passage:`` and
    ``embed_query`` prefixes ``query:``.
    """

    def __init__(
        self,
        model_name: str = rag_config.EMBEDDING_MODEL,
        *,
        device: str | None = None,
        encode_kwargs: dict | None = None,
    ) -> None:
        self.model_name = model_name
        self.device = device or resolve_torch_device(rag_config.TORCH_DEVICE)
        kwargs = encode_kwargs or {"normalize_embeddings": True}
        self._inner = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={"device": self.device},
            encode_kwargs=kwargs,
            query_encode_kwargs=dict(kwargs),
        )

    @staticmethod
    def _passage(text: str) -> str:
        return text if text.startswith("passage:") else f"passage: {text}"

    @staticmethod
    def _query(text: str) -> str:
        return text if text.startswith("query:") else f"query: {text}"

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self._inner.embed_documents([self._passage(t) for t in texts])

    def embed_query(self, text: str) -> list[float]:
        return self._inner.embed_query(self._query(text))

    async def aembed_documents(self, texts: list[str]) -> list[list[float]]:
        return await self._inner.aembed_documents([self._passage(t) for t in texts])

    async def aembed_query(self, text: str) -> list[float]:
        return await self._inner.aembed_query(self._query(text))
