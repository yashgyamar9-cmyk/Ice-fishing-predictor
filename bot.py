import os
import json
import logging
import requests

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("GAMEDATA_API_KEY")

API_URL = "https://api.gamedata365.com/v1/live"

logging.basicConfig(level=logging.INFO)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎣 ICE FISHING ANALYZER\n\n"
        "Welcome!\n\n"
        "/live - Check live API data\n"
        "/predict - Analyse available data\n"
        "/history - View recent data\n"
        "/accuracy - Prediction tracking"
    )


async def live(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔄 Fetching live data...")

    try:
        response = requests.get(
            API_URL,
            headers={"X-API-Key": API_KEY},
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        result = json.dumps(data, indent=2)

        await update.message.reply_text(
            "📡 API RESPONSE:\n\n" + result[:3500]
        )

    except Exception as e:
        await update.message.reply_text(
            f"❌ API Error: {str(e)[:500]}"
        )


async def predict(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔍 Prediction analysis\n\n"
        "Waiting for verified Ice Fishing game data.\n"
        "No guaranteed prediction is possible."
    )


async def history(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 History will be available after connecting game data."
    )


async def accuracy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎯 Accuracy tracking will start after verified predictions."
    )


def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN is missing")

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("live", live))
    app.add_handler(CommandHandler("predict", predict))
    app.add_handler(CommandHandler("history", history))
    app.add_handler(CommandHandler("accuracy", accuracy))

    print("Telegram bot is running!")

    app.run_polling()


if __name__ == "__main__":
    main()
