# VAN-TRADE
VAN TRADE - Intelligent Crypto Trading Analysis Platform

import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to VANTRADE!\n"
        "Intelligent Crypto Trading Analysis Platform\n\n"
        "ربات وان‌ترید با موفقیت فعال شد."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "دستورات VANTRADE:\n"
        "/start - شروع\n"
        "/help - راهنما\n"
        "/status - وضعیت ربات"
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "VANTRADE: Bot system is online."
    )


def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not configured.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))

    print("VANTRADE is starting...")
    app.run_polling()


if __name__ == "__main__":
    main()
