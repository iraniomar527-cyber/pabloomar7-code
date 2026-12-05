main dot py 
import os
import logging
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ==================================
# AXIOM CODE RUNNER - CORE
# ==================================

TOKEN = os.environ["BOT_TOKEN"]
OWNER_ID = int(os.environ["OWNER_ID"])

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

PLATFORMS = [
    "Instagram",
    "TikTok",
    "YouTube",
    "Telegram",
    "Facebook",
    "X"
]

def is_owner(update):
    return (
        update.effective_user is not None
        and update.effective_user.id == OWNER_ID
    )

def main_menu():
    keyboard = [
        [
            InlineKeyboardButton("📱 المنصات", callback_data="platforms"),
            InlineKeyboardButton("🛡️ الحماية", callback_data="security"),
        ],
        [
            InlineKeyboardButton("📝 المنشورات", callback_data="posts"),
            InlineKeyboardButton("📢 البلاغات", callback_data="reports"),
        ],
        [
            InlineKeyboardButton("💻 أدوات المطور", callback_data="developer"),
            InlineKeyboardButton("📊 الإحصائيات", callback_data="stats"),
        ],
        [
            InlineKeyboardButton("ℹ️ المساعدة", callback_data="help"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_owner(update):
        await update.message.reply_text("Access denied.")
        return

    await update.message.reply_text(
        "☢️ AXIOM CODE RUNNER PRO\n\n"
        "تم تشغيل مركز التحكم.\n"
        "اختر القسم الذي تريد استخدامه:",
        reply_markup=main_menu()
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_owner(update):
        return

    await update.message.reply_text(
        "☢️ AXIOM CONTROL PANEL",
        reply_markup=main_menu()
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.from_user.id != OWNER_ID:
        await query.edit_message_text("Access denied.")
        return

    sections = {
        "platforms": (
            "📱 SOCIAL PLATFORMS\n\n"
            "Instagram\nTikTok\nYouTube\n"
            "Telegram\nFacebook\nX\n\n"
            "اختر منصة لإعداد أدواتها."
        ),
        "security": (
            "🛡️ ACCOUNT SECURITY\n\n"
            "• قائمة حماية الحسابات\n"
            "• مراجعة إعدادات الخصوصية\n"
            "• التحقق بخطوتين\n"
            "• مراجعة الجلسات النشطة\n"
            "• إرشادات استعادة الحساب"
        ),
        "posts": (
            "📝 CONTENT MANAGER\n\n"
            "استخدم الأمر:\n"
            "/caption نص المنشور\n\n"
            "سيجهز لك البوت نسخة منسقة."
        ),
        "reports": (
            "📢 REPORT CENTER\n\n"
            "استخدم الأمر:\n"
            "/report المنصة | الرابط | السبب\n\n"
            "سيجهز البوت مسودة بلاغ حقيقية "
            "تراجعها قبل إرسالها للمنصة."
        ),
        "developer": (
            "💻 DEVELOPER TOOLS\n\n"
            "/codehelp - مساعدة برمجية\n"
            "/status - حالة النظام\n\n"
            "لا ينفذ البوت أوامر مجهولة "
            "على الخادم."
        ),
        "stats": (
            "📊 ANALYTICS\n\n"
            "الإحصائيات الفعلية تتطلب ربط "
            "واجهة API الرسمية للمنصة "
            "ومنح الصلاحيات المناسبة."
        ),
        "help": (
            "COMMANDS\n\n"
            "/start - تشغيل البوت\n"
            "/menu - القائمة\n"
            "/caption - تجهيز منشور\n"
            "/report - تجهيز بلاغ\n"
            "/security - إرشادات الحماية\n"
            "/codehelp - مساعدة برمجية\n"
            "/status - حالة النظام"
        )
    }

    text = sections.get(query.data, "Unknown command.")

    await query.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup([[
            InlineKeyboardButton("⬅️ القائمة الرئيسية",
                                 callback_data="home")
        ]])
    )

    if query.data == "home":
        await query.edit_message_text(
            "☢️ AXIOM CONTROL PANEL",
            reply_markup=main_menu()
        )


async def caption(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_owner(update):
        return

    text = " ".join(context.args).strip()

    if not text:
        await update.message.reply_text(
            "استخدم:\n/caption اكتب موضوع المنشور"
        )
        return

    await update.message.reply_text(
        "📝 CONTENT DRAFT\n\n"
        f"{text}\n\n"
        "#محتوى #تواصل_اجتماعي\n\n"
        "راجع النص قبل النشر."
    )


async def report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_owner(update):
        return

    data = " ".join(context.args)

    if "|" not in data:
        await update.message.reply_text(
            "الاستخدام:\n"
            "/report TikTok | رابط المنشور | وصف المشكلة"
        )
        return

    parts = [x.strip() for x in data.split("|", 2)]

    if len(parts) != 3 or not all(parts):
        await update.message.reply_text(
            "أدخل المنصة والرابط ووصف المشكلة."
        )
        return

    platform, link, reason = parts

    if not link.startswith(("https://", "http://")):
        await update.message.reply_text("الرابط غير صالح.")
        return

    draft = (
        "📢 REPORT DRAFT\n\n"
        f"Platform: {platform}\n"
        f"Post: {link}\n"
        f"Reason: {reason}\n\n"
        "يرجى مراجعة البلاغ وتقديمه "
        "عبر قناة المنصة الرسمية."
    )

    await update.message.reply_text(draft)


async def security(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_owner(update):
        return

    await update.message.reply_text(
        "🛡️ SECURITY CHECKLIST\n\n"
        "1. فعّل المصادقة الثنائية.\n"
        "2. راجع الأجهزة المتصلة.\n"
        "3. استخدم كلمة مرور فريدة.\n"
        "4. لا تشارك رموز الدخول.\n"
        "5. راجع صلاحيات التطبيقات.\n"
        "6. احذف الجلسات غير المعروفة."
    )


async def codehelp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_owner(update):
        return

    await update.message.reply_text(
        "💻 AXIOM DEVELOPER\n\n"
        "أرسل وصف المشكلة البرمجية "
        "أو رسالة الخطأ لتحليلها.\n\n"
        "الأوامر البرمجية لا تنفذ مباشرة "
        "على خادم البوت."
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_owner(update):
        return

    await update.message.reply_text(
        "☢️ AXIOM STATUS\n\n"
        "Telegram: ONLINE\n"
        "Python Core: ONLINE\n"
        "Access Control: ENABLED\n"
        "Report Drafts: ENABLED\n"
        "Social API: NOT CONNECTED"
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", menu))
    app.add_handler(CommandHandler("caption", caption))
    app.add_handler(CommandHandler("report", report))
    app.add_handler(CommandHandler("security", security))
    app.add_handler(CommandHandler("codehelp", codehelp))
    app.add_handler(CommandHandler("status", status))

    app.add_handler(CallbackQueryHandler(buttons))

    print("AXIOM CODE RUNNER ONLINE")

    app.run_polling()


if __name__ == "__main__":
    main()
