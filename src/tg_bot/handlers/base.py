from aiogram import Router, types
from aiogram.filters import Command, CommandStart
from src.tg_bot.messages import ABOUT_TEXT, START_TEXT

router = Router(name="base_router")


@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(START_TEXT)


@router.message(Command("about"))
async def cmd_about(message: types.Message):
    await message.answer(ABOUT_TEXT)
