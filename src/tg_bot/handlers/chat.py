import logging

from aiogram import Router, types
from aiogram.utils.chat_action import ChatActionSender
from src.agent.runner import AgentRunner
from src.tg_bot.handlers.feedback import get_feedback_markup
from src.tg_bot.utils.message_sender import send_text_chunks

logger = logging.getLogger(__name__)

router = Router(name="chat_router")


@router.message()
async def handle_user_question(message: types.Message, agent_runner: AgentRunner):
    text = (message.text or "").strip()
    if not text:
        await message.answer("Please send your question as text.")
        return

    try:
        async with ChatActionSender.typing(bot=message.bot, chat_id=message.chat.id):
            reply_text, trace_id = await agent_runner.ask(
                text=text,
                user_id=str(message.from_user.id),
                session_id=str(message.chat.id),
                message_id=str(message.message_id),
            )

            reply_markup = get_feedback_markup(trace_id) if trace_id else None

            await send_text_chunks(message, reply_text, reply_markup=reply_markup)

    except Exception:
        logger.exception(
            "Failed to handle question user_id=%s chat_id=%s",
            message.from_user.id,
            message.chat.id,
        )
        error_msg = "Something went wrong while contacting the Storyteller. Please try again later."
        await message.answer(error_msg, parse_mode=None)
