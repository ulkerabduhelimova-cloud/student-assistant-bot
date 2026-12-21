from datetime import datetime
from zoneinfo import ZoneInfo
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from telegram.ext import Application

from storage import DeadlineStorage

TZ = ZoneInfo("Asia/Baku")


def start_scheduler(app: Application, storage: DeadlineStorage) -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler(timezone=TZ)

    async def check_deadlines():
        now = datetime.now(TZ)
        rows = storage.get_pending_reminders()

        for row in rows:
            due = datetime.strptime(row["due_at"], "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
            diff_seconds = (due - now).total_seconds()
            diff_hours = diff_seconds / 3600

            if diff_seconds <= 0:
                continue

            if not row["reminded_24h"] and diff_hours <= 24:
                await app.bot.send_message(
                    chat_id=row["user_id"],
                    text=f"⏰ 24 saat qaldı!\n\n📌 {row['title']}\n🗓 {row['due_at']}",
                )
                storage.mark_reminded(row["id"], "reminded_24h")

            if not row["reminded_1h"] and diff_hours <= 1:
                await app.bot.send_message(
                    chat_id=row["user_id"],
                    text=f"🚨 1 saat qaldı!\n\n📌 {row['title']}\n🗓 {row['due_at']}",
                )
                storage.mark_reminded(row["id"], "reminded_1h")

    scheduler.add_job(check_deadlines, "interval", minutes=1)
    scheduler.start()
    return scheduler
