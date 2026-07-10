import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import httpx
from httpx_socks import AsyncProxyTransport, SyncProxyTransport
from langchain_openai import ChatOpenAI
from src.config import config
from src.services.ssh_tunnel import socks_tunnel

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
    if config.LLM_PROXY_MODE == "direct":
        logger.info("LLM proxy mode: direct (no SSH tunnel)")
        yield None
        return

    logger.info("LLM proxy mode: ssh")
    async with socks_tunnel(
        ssh_host=config.SSH_HOST,
        ssh_port=config.SSH_PORT,
        ssh_user=config.SSH_USER,
        ssh_pkey=config.SSH_PRIVATE_KEY_PATH,
    ) as proxy_url:
        yield proxy_url


@asynccontextmanager
async def get_llm_client(http_timeout_s: float = 120.0, **llm_kwargs):
    """
    Возвращает готовый ChatOpenAI.
    При LLM_PROXY_MODE=ssh поднимает SOCKS-туннель; при direct — прямое соединение.
    """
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
