import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TEXTS = {
    "fa": ["به ارزان کده خوش آمدید 🌸", "عکس‌ها 📷", "ویدیوها 🎬", "زیرمجموعه‌های من 👥", "درباره ما ℹ️"],
    "en": ["Welcome to Affordable Store 🌸", "Photos 📷", "Videos 🎬", "Your Referrals 👥", "About Us ℹ️"],
    "ru": ["Добро пожаловать 🌸", "Фото 📷", "Видео 🎬", "Мои приглашения 👥", "О нас ℹ️"]
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("فارسی 🇮🇷", callback_data="lang_fa")],
        [InlineKeyboardButton("English 🇬🇧", callback_data="lang_en")],
        [InlineKeyboardButton("Русский 🇷🇺", callback_data="lang_ru")]
    ]
    await update.message.reply_text(
        "Choose your language / زبان را انتخاب کنید:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    if q.data.startswith("lang_"):
        lang = q.data.split("_")[1]
        context.user_data["lang"] = lang
        t = TEXTS[lang]
        keyboard = [
            [InlineKeyboardButton(t[1], callback_data="photos")],
            [InlineKeyboardButton(t[2], callback_data="videos")],
            [InlineKeyboardButton(t[3], callback_data="referrals")],
            [InlineKeyboardButton(t[4], callback_data="about")]
        ]
        await q.edit_message_text(t[0], reply_markup=InlineKeyboardMarkup(keyboard))
    else:
        await q.answer("این بخش هنوز آماده نشده است.", show_alert=True)

def main():
    token = os.environ["BOT_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
