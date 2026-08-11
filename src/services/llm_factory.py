import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import httpx
from langchain_openai import ChatOpenAI

logger = logging.getLogger(__name__)


def _http_timeout(http_timeout_s: float) -> httpx.Timeout:
    return httpx.Timeout(
        connect=30.0,
        read=http_timeout_s,
        write=60.0,
        pool=60.0,
    )


@asynccontextmanager
async def httpx_clients(
    proxy_url: str | None,
    *,
    timeout: httpx.Timeout,
) -> AsyncIterator[tuple[httpx.Client, httpx.AsyncClient]]:
    if proxy_url:
        try:
            from httpx_socks import AsyncProxyTransport, SyncProxyTransport
        except ImportError as exc:
            raise ImportError(
                "SOCKS proxy requested but httpx-socks is not installed. "
                "Install with: uv sync --extra local"
            ) from exc

        async_transport = AsyncProxyTransport.from_url(proxy_url)
        sync_transport = SyncProxyTransport.from_url(proxy_url)
        async with httpx.AsyncClient(
            transport=async_transport, timeout=timeout
        ) as http_async_client:
            with httpx.Client(transport=sync_transport, timeout=timeout) as http_client:
                yield http_client, http_async_client
        return

    async with httpx.AsyncClient(timeout=timeout) as http_async_client:
        with httpx.Client(timeout=timeout) as http_client:
            yield http_client, http_async_client


@asynccontextmanager
async def _llm_proxy_url() -> AsyncIterator[str | None]:
    """Optional private overlay: src/services/_local_proxy.py (gitignored)."""
    try:
        from src.services._local_proxy import llm_proxy_url as local_llm_proxy_url
    except ImportError:
        logger.info("LLM proxy: direct (no local overlay)")
        yield None
        return

    async with local_llm_proxy_url() as proxy_url:
        yield proxy_url


@asynccontextmanager
async def get_llm_client(http_timeout_s: float = 120.0, **llm_kwargs):
    """Yield a configured ChatOpenAI client (direct, or local overlay proxy if present)."""
    timeout = _http_timeout(http_timeout_s)

    async with _llm_proxy_url() as proxy_url:  # noqa: SIM117
        async with httpx_clients(proxy_url, timeout=timeout) as (
            http_client,
            http_async_client,
        ):
            yield ChatOpenAI(
                http_client=http_client,
                http_async_client=http_async_client,
                **llm_kwargs,
            )
