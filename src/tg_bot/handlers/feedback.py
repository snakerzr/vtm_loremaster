import logging

from aiogram import Router, types
from aiogram.filters.callback_data import CallbackData
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from langfuse import get_client

logger = logging.getLogger(__name__)

router = Router(name="feedback_router")


class FeedbackCallback(CallbackData, prefix="fb"):
    vote: int
    trace_id: str


def get_feedback_markup(trace_id: str) -> InlineKeyboardMarkup | None:
    tid = trace_id.strip()
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="👍",
                    callback_data=FeedbackCallback(vote=1, trace_id=tid).pack(),
                ),
                InlineKeyboardButton(
                    text="👎",
                    callback_data=FeedbackCallback(vote=0, trace_id=tid).pack(),
                ),
            ]
        ]
    )


@router.callback_query(FeedbackCallback.filter())
async def handle_feedback_callback(
    callback: types.CallbackQuery,
    callback_data: FeedbackCallback,
) -> None:
    """Inline like/dislike buttons on a reply (vote + Langfuse trace_id)."""
    value = 1.0 if callback_data.vote == 1 else 0.0
    trace_id = callback_data.trace_id

    if not callback.message:
        await callback.answer()
        return

    try:
        get_client().create_score(
            name="telegram_feedback",
            value=value,
            trace_id=trace_id,
            data_type="BOOLEAN",
            metadata={
                "telegram_user_id": callback.from_user.id if callback.from_user else None,
                "telegram_chat_id": callback.message.chat.id,
            },
        )
    except Exception:
        logger.exception("Langfuse create_score failed trace_id=%s", trace_id)
        await callback.answer("Could not save your feedback.", show_alert=True)
        return

    await callback.answer("Thanks for the feedback!")
    try:
        await callback.message.edit_reply_markup(reply_markup=None)
    except Exception:
        logger.debug("edit_reply_markup failed", exc_info=True)
