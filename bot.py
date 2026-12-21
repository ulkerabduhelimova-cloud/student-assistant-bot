import logging
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

from config import BOT_TOKEN, DB_PATH, ALLOWED_USER_IDS
from storage import DeadlineStorage
from scheduler import start_scheduler

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

storage = DeadlineStorage(DB_PATH)


def is_allowed(user_id: int) -> bool:
    return not ALLOWED_USER_IDS or user_id in ALLOWED_USER_IDS


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_allowed(update.effective_user.id):
        await update.message.reply_text("Bu botdan istifadə icazəniz yoxdur.")
        return

    text = (
        "Salam! Mən Deadline Xatırladıcı botuyam 📚\n\n"
        "Komandalar:\n"
        "/add YYYY-MM-DD HH:MM Başlıq — Yeni deadline əlavə et\n"
        "/list — Bütün deadlinelara bax\n"
        "/del ID — Deadlineni sil\n\n"
        "Nümunə:\n"
        "/add 2026-12-25 18:00 Fizika layihəsi"
    )
    await update.message.reply_text(text)


async def add(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_allowed(update.effective_user.id):
        return

    if len(context.args) < 3:
        await update.message.reply_text(
            "Düzgün format: /add YYYY-MM-DD HH:MM Başlıq\n"
            "Nümunə: /add 2026-12-25 18:00 Fizika layihəsi"
        )
        return

    date_str = context.args[0]
    time_str = context.args[1]
    title = " ".join(context.args[2:]).strip()
    due_at = f"{date_str} {time_str}"

    try:
        datetime.strptime(due_at, "%Y-%m-%d %H:%M")
    except ValueError:
        await update.message.reply_text("Tarix formatı səhvdir! Format: YYYY-MM-DD HH:MM")
        return

    item_id = storage.add_deadline(update.effective_user.id, title, due_at)
    await update.message.reply_text(
        f"✅ Əlavə edildi!\nID: {item_id}\n📌 {title}\n🗓 {due_at}"
    )


async def list_items(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_allowed(update.effective_user.id):
        return

    rows = storage.list_deadlines(update.effective_user.id)
    if not rows:
        await update.message.reply_text("Hazırda heç bir deadline yoxdur.")
        return

    lines = ["📋 Sənin deadlineların:"]
    for row in rows:
        lines.append(f"#{row['id']} — {row['title']} ({row['due_at']})")

    await update.message.reply_text("\n".join(lines))


async def delete_item(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_allowed(update.effective_user.id):
        return

    if not context.args or not context.args[0].isdigit():
        await update.message.reply_text("Düzgün format: /del ID\nNümunə: /del 1")
        return

    deadline_id = int(context.args[0])
    deleted = storage.delete_deadline(update.effective_user.id, deadline_id)
    if deleted:
        await update.message.reply_text(f"🗑 #{deadline_id} silindi.")
    else:
        await update.message.reply_text(f"#{deadline_id} tapılmadı.")


async def post_init(app: Application) -> None:
    start_scheduler(app, storage)


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add))
    app.add_handler(CommandHandler("list", list_items))
    app.add_handler(CommandHandler("del", delete_item))
    app.run_polling()


if __name__ == "__main__":
    main()
