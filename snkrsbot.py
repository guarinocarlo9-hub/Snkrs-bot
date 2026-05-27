import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TELEGRAM_TOKEN = 8266129054: AAETegWdU9x0YuFDm5]371j5AY8
MxQAPn60

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👟 SNKRS Alert Bot attivo!\n\n"
        "Comandi disponibili:\n"
        "/drops - ultime release\n"
        "/shock - monitor shock drops\n"
        "/help - aiuto"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Questo bot monitora release e restock SNKRS."
    )

async def drops(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://api.nike.com/product_feed/threads/v2"
        params = {
            "filter": "marketplace(IT)",
            "anchor": "0",
            "count": "5"
        }

        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        objects = data.get("objects", [])

        if not objects:
            await update.message.reply_text("Nessuna release trovata.")
            return

        msg = "🔥 Ultime release SNKRS:\n\n"

        for item in objects[:5]:
            title = item.get("publishedContent", {}).get("properties", {}).get("title", "Sneaker")
            msg += f"• {title}\n"

        await update.message.reply_text(msg)

    except Exception as e:
        await update.message.reply_text(f"Errore: {e}")

async def shock(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚡ Shock drop monitor attivo.\n"
        "Configura un cron job o scheduler per notifiche automatiche."
    )

def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("drops", drops))
    app.add_handler(CommandHandler("shock", shock))

    print("Bot avviato...")
    app.run_polling()
