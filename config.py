import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
DB_PATH = os.getenv("DB_PATH", "data/deadlines.db")

_raw_ids = os.getenv("ALLOWED_USER_IDS", "").strip()
ALLOWED_USER_IDS = {
    int(x.strip()) for x in _raw_ids.split(",") if x.strip().isdigit()
}

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN .env faylinda tapilmadi!")