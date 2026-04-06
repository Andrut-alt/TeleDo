import asyncio
import logging
import sys
import os
from aiogram import Bot, Dispatcher, html, BaseMiddleware
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message, ReactionTypeEmoji
from aiogram import F
from utils import formatter, send_data_api
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
MY_ID = int(os.getenv("MY_ID"))

dp = Dispatcher()


@dp.message(CommandStart(), F.from_user.id == MY_ID)
async def command_start_handler(message: Message) -> None:
    """
    This handler receives messages with `/start` command
    """
    await message.answer(
        f"Hello, {html.bold(message.from_user.full_name)}\nI'm ready for your tasks!"
    )


@dp.message(F.from_user.id == MY_ID)
async def echo_handler(message: Message) -> None:
    """
    Handler will forward receive a message back to the sender

    """
    try:
        text = formatter(message.text)
        await send_data_api(text)
        await message.react([ReactionTypeEmoji(emoji="👍")])

    except Exception as e:
        logging.info(f"There is a problem:{e}")


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
