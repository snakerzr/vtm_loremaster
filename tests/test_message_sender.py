"""Telegram sending tests: paragraph spacing and splitting long messages."""

from aiogram.enums import ParseMode
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from src.tg_bot.utils.message_sender import (
    inject_paragraph_spacing_comments,
    send_text_chunks,
)


class FakeMessage:
    def __init__(self):
        self.sent: list[dict] = []

    async def answer(self, text, parse_mode=None, reply_markup=None):
        self.sent.append({"text": text, "parse_mode": parse_mode, "reply_markup": reply_markup})


def _markup() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="ok", callback_data="x")]]
    )


def test_inject_adds_comment_between_paragraphs():
    assert (
        inject_paragraph_spacing_comments("Paragraph one.\n\nParagraph two.")
        == "Paragraph one.\n\n<!-- -->\n\nParagraph two."
    )


def test_inject_does_not_touch_fenced_code():
    text = "Before code.\n\n```python\na = 1\n\nb = 2\n```\n\nAfter code."
    result = inject_paragraph_spacing_comments(text)
    assert "```python\na = 1\n\nb = 2\n```" in result
    assert result.count("<!-- -->") == 2


async def test_empty_text_sends_nothing():
    message = FakeMessage()
    await send_text_chunks(message, "   \n  ")
    assert message.sent == []


async def test_short_text_sent_as_single_message_with_markup():
    message = FakeMessage()
    await send_text_chunks(message, "Short answer.", reply_markup=_markup())

    assert len(message.sent) == 1
    assert message.sent[0]["parse_mode"] == ParseMode.MARKDOWN_V2
    assert message.sent[0]["reply_markup"] is not None


async def test_long_text_is_split_and_markup_only_on_last_part():
    message = FakeMessage()
    long_text = "\n\n".join(f"Paragraph number {i}. " + "word " * 120 for i in range(12))
    await send_text_chunks(message, long_text, reply_markup=_markup())

    assert len(message.sent) > 1
    assert all(len(part["text"]) <= 4096 for part in message.sent)
    assert all(part["reply_markup"] is None for part in message.sent[:-1])
    assert message.sent[-1]["reply_markup"] is not None
