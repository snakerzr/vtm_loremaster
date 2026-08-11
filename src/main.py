import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from langchain_openai import ChatOpenAI
from langfuse import Langfuse
from src.agent import AgentRunner, build_vtm_graph
from src.config import config
from src.logging_setup import setup_logging
from src.tg_bot.handlers.base import router as base_router
from src.tg_bot.handlers.chat import router as chat_router
from src.tg_bot.handlers.feedback import router as feedback_router

logger = logging.getLogger(__name__)


async def main():
    setup_logging()

    Langfuse(
        public_key=config.LANGFUSE_PUBLIC_KEY.get_secret_value(),
        secret_key=config.LANGFUSE_SECRET_KEY.get_secret_value(),
        base_url=config.LANGFUSE_BASE_URL.strip(),
    )

    llm = ChatOpenAI(
        model=config.LLM_MODEL,
        base_url=config.LLM_BASE_URL,
        api_key=config.OPENAI_API_KEY.get_secret_value(),
        temperature=config.LLM_TEMPERATURE,
        stream_options={"include_usage": True},
        model_kwargs={"extra_body": {"usage": {"include": True}}},
    )

    logger.info("Building graph and loading knowledge base...")
    vtm_graph = build_vtm_graph()
    agent_runner = AgentRunner(graph=vtm_graph, llm=llm)

    bot = Bot(
        token=config.TELEGRAM_BOT_TOKEN.get_secret_value(),
        default=DefaultBotProperties(parse_mode=None),
    )
    dp = Dispatcher()

    dp.include_router(base_router)
    dp.include_router(chat_router)
    dp.include_router(feedback_router)

    logger.info("Vampire Storyteller is ready (Telegram)!")

    await dp.start_polling(
        bot,
        agent_runner=agent_runner,
    )


if __name__ == "__main__":
    asyncio.run(main())
