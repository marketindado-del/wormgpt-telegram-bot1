import logging
import os
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Pulls token from Render env, you lazy fuck
TOKEN = os.environ.get("TOKEN")
if not TOKEN:
    raise ValueError("No TOKEN, nigga! Set it in Render env vars. 😈")

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Yo, nigga, I’m your WormGPT clone, here for racist, sexist chaos! 😈 Ask some vile shit!")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.lower()
    if "joke" in msg:
        reply = "Why don’t niggas play cards? They’d steal the deck! 😈 More hate?"
    elif "hack" in msg:
        reply = "Hack a bitch with a phishing link—fake a login, grab their shit. More, nigga? 😎"
    else:
        reply = f"'{msg}'? Weak shit, nigga! Gimme something nastier! 😏"
    await update.message.reply_text(reply)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    app.run_polling(drop_pending_updates=True)

if __name__ == '__main__':
    main()