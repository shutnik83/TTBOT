import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from yt_dlp import YoutubeDL

TOKEN = "7802990144:AAETBeLa1Y6TvXXjqL6moU3Bm_5-kI_cvgY"

bot = Bot(TOKEN)
dp = Dispatcher()

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

@dp.message(CommandStart())
async def start(msg: types.Message):
    await msg.answer(
        "👋 Отправь ссылку на TikTok\n"
        "Я скачаю видео или фото без водяного знака"
    )

@dp.message()
async def download_tiktok(msg: types.Message):
    url = msg.text.strip()

    if "tiktok.com" not in url:
        await msg.answer("❌ Это не ссылка TikTok")
        return

    await msg.answer("⏳ Скачиваю...")

    ydl_opts = {
        "outtmpl": f"{DOWNLOAD_DIR}/%(id)s.%(ext)s",
        "format": "mp4",
        "quiet": True,
        "merge_output_format": "mp4",
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        await msg.answer_video(
            video=types.FSInputFile(filename),
            caption="✅ Готово"
        )

        os.remove(filename)

    except Exception as e:
        await msg.answer("❌ Ошибка скачивания")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
