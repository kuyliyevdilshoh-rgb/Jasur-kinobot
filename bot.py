import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
TOKEN = os.getenv("BOT_TOKEN")
#Kino bazasi: kod -> (nomi, kanal_xabari_yoki_havola)
MOVIES = {
"101": ("Interstellar", "https://t.me/example_channel/1"),
"102": ("Inception", "https://t.me/example_channel/2"),
}
dp = Dispatcher()
@dp.message(CommandStart())
async def start_handler(message: Message):
await message.answer(
"Salom! Jasur kinobotga xush kelibsiz.\n"
"Kino kodini yuboring (masalan: 101)."
)
@dp.message(F.text)
async def movie_handler(message: Message):
code = message.text.strip()
if code in MOVIES:
title, link = MOVIES[code]
await message.answer(f"🎬 {title}\n👉 {link}")
else:
await message.answer("Bunday kodli kino topilmadi. Boshqa kod yuboring.")
async def main():
if not TOKEN:
raise RuntimeError("BOT_TOKEN environment variable o'rnatilmagan!")
bot = Bot(token=TOKEN)
await dp.start_polling(bot)
if __name__ == "__main__":
asyncio.run(main())
