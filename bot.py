import os
import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

WELCOME_TEXT = (
    "🔥 <b>SK ANIME IS ON TOP</b> 🔥\n\n"
    "👋 Welcome, {name}!\n\n"
    "🌟 Anime lovers ki duniya mein aapka swagat hai!\n"
    "🍥 Yahan milega anime ka zabardast experience.\n\n"
    "⚡ <b>Stay Connected. Stay Otaku.</b>\n"
    "❤️ <b>SK ANIME — ALWAYS ON TOP!</b>"
)

def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("📢 Join Channel", url="https://t.me/"),
            InlineKeyboardButton("ℹ️ About", callback_data="about"),
        ],
        [InlineKeyboardButton("🆘 Help", callback_data="help")],
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    first_name = user.first_name if user else "Anime Fan"
    await update.effective_message.reply_text(
        WELCOME_TEXT.format(name=first_name),
        parse_mode="HTML",
        reply_markup=main_keyboard(),
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "🆘 <b>SK ANIME BOT — HELP</b>\n\n"
        "/start — Welcome message\n"
        "/help — Help menu\n"
        "/about — About this bot\n\n"
        "Kisi bhi madad ke liye bot admin se contact karein.",
        parse_mode="HTML",
    )

async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "🔥 <b>SK ANIME IS ON TOP</b>\n\n"
        "A community bot made for anime fans.\n"
        "❤️ Thanks for being part of the SK ANIME family!",
        parse_mode="HTML",
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "about":
        text = (
            "🔥 <b>SK ANIME IS ON TOP</b>\n\n"
            "Anime fans ke liye ek friendly community bot. ❤️"
        )
    elif query.data == "help":
        text = (
            "🆘 <b>HELP MENU</b>\n\n"
            "/start — Welcome\n/help — Help\n/about — About"
        )
    else:
        text = "Unknown option."

    await query.message.reply_text(text, parse_mode="HTML")

def main() -> None:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "BOT_TOKEN environment variable missing. "
            "Set it to your Telegram bot token from @BotFather."
        )

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about_command))
    app.add_handler(CallbackQueryHandler(button_handler))
    logger.info("SK ANIME bot is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
