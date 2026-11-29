
import os
import logging
import asyncio
import threading

from flask import Flask, jsonify
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify({
        "status": "ok",
        "service": "HAMOUDI Cyber Security PRO"
    })


@app.get("/health")
def health():
    return jsonify({"status": "healthy"})


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛡️ أهلاً بك في HAMOUDI Cyber Security PRO\n\n"
        "مساعدك للتوعية بالأمن السيبراني وحماية حساباتك.\n\n"
        "/scan - إرشادات فحص الروابط\n"
        "/security - نصائح الأمن السيبراني\n"
        "/password - نصائح كلمات المرور\n"
        "/phone - حماية الهاتف\n"
        "/pro - مزايا PRO\n"
        "/help - المساعدة\n\n"
        "🔐 أمانك الرقمي يبدأ من هنا."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📚 أوامر البوت:\n"
        "/start - بدء التشغيل\n"
        "/scan - إرشادات فحص الروابط\n"
        "/security - نصائح الحماية\n"
        "/password - كلمات المرور\n"
        "/phone - حماية الهاتف\n"
        "/pro - مزايا PRO\n"
        "/about - معلومات البوت"
    )


async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔎 إرشادات فحص الروابط\n\n"
        "لا تفتح الروابط المشبوهة ولا تدخل بياناتك فيها.\n"
        "الفحص الآلي للروابط لم يتم تفعيله بعد."
    )


async def security(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛡️ نصائح الأمن السيبراني:\n\n"
        "1. فعّل المصادقة الثنائية.\n"
        "2. لا تشارك رموز التحقق.\n"
        "3. حدّث هاتفك وتطبيقاتك.\n"
        "4. تجنب الروابط المجهولة.\n"
        "5. استخدم كلمة مرور مختلفة لكل حساب."
    )


async def password(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔐 حماية كلمات المرور:\n\n"
        "استخدم كلمة مرور طويلة وفريدة.\n"
        "اجمع بين الحروف والأرقام والرموز.\n"
        "لا تستخدم اسمك أو تاريخ ميلادك.\n"
        "لا ترسل كلمة مرورك إلى البوت."
    )


async def phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📱 حماية الهاتف:\n\n"
        "1. ثبّت التطبيقات من المتاجر الرسمية.\n"
        "2. راجع أذونات التطبيقات.\n"
        "3. استخدم قفل شاشة قويًا.\n"
        "4. حدّث نظام الهاتف.\n"
        "5. تجنب شبكات Wi-Fi غير الموثوقة."
    )


async def pro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⭐ HAMOUDI PRO\n\n"
        "نعمل على تجهيز:\n"
        "• فحص الروابط المتقدم.\n"
        "• سجل الفحوصات والتقارير.\n"
        "• أدوات حماية إضافية.\n\n"
        "🚧 الاشتراكات لم تُفعّل بعد."
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛡️ HAMOUDI Cyber Security PRO\n"
        "بوت للتوعية بالأمن السيبراني وحماية المستخدمين."
    )


def build_bot():
    bot = Application.builder().token(TOKEN).build()

    bot.add_handler(CommandHandler("start", start))
    bot.add_handler(CommandHandler("help", help_command))
    bot.add_handler(CommandHandler("scan", scan))
    bot.add_handler(CommandHandler("security", security))
    bot.add_handler(CommandHandler("password", password))
    bot.add_handler(CommandHandler("phone", phone))
    bot.add_handler(CommandHandler("pro", pro))
    bot.add_handler(CommandHandler("about", about))

    return bot


def run_bot():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    bot = build_bot()

    try:
        loop.run_until_complete(bot.initialize())
        loop.run_until_complete(bot.start())
        loop.run_until_complete(bot.updater.start_polling())

        logger.info("HAMOUDI Telegram Bot started")
        loop.run_forever()

    except Exception:
        logger.exception("Telegram bot failed")

    finally:
        if bot.updater.running:
            loop.run_until_complete(bot.updater.stop())

        if bot.running:
            loop.run_until_complete(bot.stop())

        loop.run_until_complete(bot.shutdown())
        loop.close()


if TOKEN:
    threading.Thread(
        target=run_bot,
        daemon=True,
        name="telegram-bot"
    ).start()
else:
    logger.warning("TELEGRAM_BOT_TOKEN is missing")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
