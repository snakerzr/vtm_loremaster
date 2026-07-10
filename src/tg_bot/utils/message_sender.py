from __future__ import annotations

import re

from aiogram import types
from aiogram.enums import ParseMode
from aiogram.types import InlineKeyboardMarkup
from telegramify_markdown import convert, split_markdownv2

_TELEGRAM_MAX_MESSAGE_LENGTH = 4096

_FENCED_CODE = re.compile(r"(```[\s\S]*?```)")


def inject_paragraph_spacing_comments(markdown: str) -> str:
    """
    Зачем: CommonMark-парсер на базе pyromark (внутри ``telegramify_markdown``) схлопывает
    подряд идущие пустые строки, поэтому соседние абзацы в Telegram визуально слипаются.
    Пустой HTML-комментарий между абзацами не виден в выводе, но не даёт парсеру убрать
    разрыв — вертикальные отступы между абзацами сохраняются.
    """

    def inject(chunk: str) -> str:
        return chunk.replace("\n\n", "\n\n<!-- -->\n\n")

    parts = _FENCED_CODE.split(markdown)
    out: list[str] = []
    for i, part in enumerate(parts):
        out.append(inject(part) if i % 2 == 0 else part)
    return "".join(out)


async def send_text_chunks(
    message: types.Message,
    text: str,
    *,
    reply_markup: InlineKeyboardMarkup | None = None,
) -> None:
    """``convert`` → (plain, entities); ``split_markdownv2`` режет и рендерит MDV2."""
    if not text.strip():
        return

    text = inject_paragraph_spacing_comments(text)
    plain, entities = convert(text, latex_escape=True)
    parts = [
        p for p in split_markdownv2(plain, entities, _TELEGRAM_MAX_MESSAGE_LENGTH) if p.strip()
    ]
    for i, part in enumerate(parts):
        markup = reply_markup if reply_markup is not None and i == len(parts) - 1 else None
        await message.answer(part, parse_mode=ParseMode.MARKDOWN_V2, reply_markup=markup)
