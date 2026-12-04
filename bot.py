import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ChatJoinRequestHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome! Public Auto Approve Bot is running."
    )

async def approve_request(update, context):
    request = update.chat_join_request

    try:
        await context.bot.approve_chat_join_request(
            chat_id=request.chat.id,
            user_id=request.from_user.id
        )
        logging.info("Approved user: %s", request.from_user.id)

    except Exception:
        logging.exception("Approval failed")

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is missing")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(ChatJoinRequestHandler(approve_request))

    print("Auto Approve Bot is running...")
    app.run_polling(
        allowed_updates=["message", "chat_join_request"]
    )

if __name__ == "__main__":
    main()
