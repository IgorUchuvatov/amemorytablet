import logging
import os

from typing import Final

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


TELEGRAM_BOT_TOKEN: Final = os.getenv("TELEGRAM_BOT_TOKEN", "")
WEBHOOK_URL: Final = os.getenv("WEBHOOK_URL", "")  # например: https://your-app.onrender.com
PORT: Final = int(os.getenv("PORT", "0"))          # выдаётся платформой (Render/Railway)


async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_first_name = update.effective_user.first_name if update.effective_user else ""
    await update.message.reply_text(
        f"Привет, {user_first_name}! Я работаю. Напиши любое сообщение — я повторю."
    )


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message and update.message.text:
        await update.message.reply_text(update.message.text)


def build_app(token: str) -> Application:
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    return app


def main() -> None:
    if not TELEGRAM_BOT_TOKEN:
        # В продакшене храните токен только в переменной окружения
        raise RuntimeError("Установите переменную окружения TELEGRAM_BOT_TOKEN")

    app = build_app(TELEGRAM_BOT_TOKEN)

    if WEBHOOK_URL and PORT:
        # Webhook-режим для бесплатных PaaS (Render/Railway)
        # URL будет: WEBHOOK_URL/<token>
        logger.info("Starting in webhook mode on port %s", PORT)
        app.run_webhook(
            listen="0.0.0.0",
            port=PORT,
            url_path=TELEGRAM_BOT_TOKEN,
            webhook_url=f"{WEBHOOK_URL.rstrip('/')}/{TELEGRAM_BOT_TOKEN}",
            allowed_updates=Update.ALL_TYPES,
        )
    else:
        # Локальный запуск (fallback)
        logger.info("Starting in polling mode")
        app.run_polling(allowed_updates=Update.ALL_TYPES, close_loop=False)


if __name__ == "__main__":
    main()
