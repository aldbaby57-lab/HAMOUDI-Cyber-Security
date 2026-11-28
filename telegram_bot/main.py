
import os
import logging
from datetime import datetime, timezone

from flask import Flask, jsonify, request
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
logger = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

app = Flask(__name__)
telegram_app = None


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
    message = (
        "🛡️ أهلاً بك في HAMOUDI Cyber Security PRO\n\n"
        "مساعدك للتوعية بالأمن السيبراني وحماية حساباتك.\n\n"
        "اختر أحد الأوامر:\n"
        "/scan - إرشادات فحص الروابط\n"
        "/security - نصائح الأمن السيبراني\n"
        "/password - نصائح كلمات المرور\n"
        "/phone - حماية الهاتف\n"
        "/pro - مزايا PRO\n"
        "/help - المساعدة\n\n"
        "🔐 أمانك الرقمي يبدأ من هنا."
    )
    await update.message.reply_text(message)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📚 أوامر البوت:\n"
        "/start - بدء التشغيل\n"
        "/scan - إرشادات فحص الروابط\n"
        "/security - نصائح الحماية\n"
        "/password - حماية كلمات المرور\n"
        "/phone - حماية الهاتف\n"
        "/pro - مزايا PRO"
    )


async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔎 فحص الروابط\n\n"
        "أرسل الرابط الذي تريد معرفة طريقة التحقق منه.\n"
        "⚠️ لا تفتح الروابط المشبوهة، ولا تدخل كلمة مرورك فيها.\n"
        "هذه النسخة تقدم إرشادات أولية فقط، ولم يتم تفعيل الفحص الآلي بعد."
    )


async def security(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛡️ نصائح الأمن السيبراني:\n\n"
        "1. فعّل المصادقة الثنائية.\n"
        "2. لا تشارك رموز التحقق مع أحد.\n"
        "3. حدّث هاتفك وتطبيقاتك باستمرار.\n"
        "4. تجنب الروابط والمرفقات المجهولة.\n"
        "5. استخدم كلمة مرور مختلفة لكل حساب."
    )


async def password(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔐 نصائح كلمة المرور:\n\n"
        "استخدم كلمة مرور طويلة وفريدة.\n"
        "اجمع بين الأحرف والأرقام والرموز.\n"
        "لا تستخدم اسمك أو تاريخ ميلادك.\n"
        "لا ترسل كلمة مرورك إلى البوت أو لأي شخص."
    )


async def phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📱 حماية الهاتف:\n\n"
        "1. ثبّت التطبيقات من المتاجر الرسمية.\n"
        "2. راجع أذونات التطبيقات.\n"
        "3. استخدم قفل شاشة قويًا.\n"
        "4. حدّث النظام باستمرار.\n"
        "5. تجنب شبكات Wi-Fi العامة غير الموثوقة."
    )


async def pro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⭐ HAMOUDI PRO\n\n"
        "نعمل على تجهيز مزايا متقدمة تشمل:\n"
        "• فحص الروابط.\n"
        "• سجل الفحوصات والتقارير.\n"
        "• إرشادات حماية متقدمة.\n\n"
        "🚧 الاشتراكات والمزايا المدفوعة لم تُفعّل بعد."
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛡️ HAMOUDI Cyber Security PRO\n"
        "بوت للتوعية بالأمن السيبراني وحماية المستخدمين."
    )


def build_telegram_app():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("scan", scan))
    application.add_handler(CommandHandler("security", security))
    application.add_handler(CommandHandler("password", password))
    application.add_handler(CommandHandler("phone", phone))
    application.add_handler(CommandHandler("pro", pro))
    application.add_handler(CommandHandler("about", about))

    return application


async def post_init(application: Application):
    await application.initialize()
    await application.start()
    await application.updater.start_polling()


async def post_shutdown(application: Application):
    if application.updater and application.updater.running:
        await application.updater.stop()
    if application.running:
        await application.stop()
    await application.shutdown()


if TOKEN:
    telegram_app = build_telegram_app()


if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not configured")

    import asyncio

    async def run():
        await telegram_app.initialize()
        await telegram_app.start()
        await telegram_app.updater.start_polling()
        logger.info("HAMOUDI Telegram Bot started")

        try:
            while True:
                await asyncio.sleep(3600)
        finally:
            await post_shutdown(telegram_app)

    asyncio.run(run())
