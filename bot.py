import os
import asyncio
from aiohttp import web
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

# توکن ربات تلگرام از متغیر محیطی Render خوانده می‌شود
BOT_TOKEN = os.environ.get("BOT_TOKEN")
# آدرس سرویس شما در Render (مثلاً https://kamal-car.onrender.com)
RENDER_URL = os.environ.get("RENDER_EXTERNAL_URL")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(
            text="🏎️ شروع بازی ماشین کمال",
            web_app=WebAppInfo(url=RENDER_URL)
        )]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "سلام! به **بازی برای کمال خانی** خوش اومدی 🔥\n\nروی دکمه زیر بزن تا وارد پیست مسابقه بشی:",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

async def serve_game(request):
    return web.FileResponse('./index.html')

async def main():
    # راه‌اندازی وب‌سرور برای نمایش فایل HTML بازی
    app = web.Application()
    app.router.add_get('/', serve_game)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 10000))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()

    # راه‌اندازی ربات تلگرام
    bot_app = Application.builder().token(BOT_TOKEN).build()
    bot_app.add_handler(CommandHandler("start", start))

    await bot_app.initialize()
    await bot_app.start()
    await bot_app.updater.start_polling()

    # نگه داشتن برنامه
    while True:
        await asyncio.sleep(3600)

if __name__ == '__main__':
    asyncio.run(main())
