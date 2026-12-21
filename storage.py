import os
import sqlite3
from typing import List


class DeadlineStorage:
    def __init__(self, db_path: str):
        self.db_path = db_path
        folder = os.path.dirname(db_path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS deadlines (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    title TEXT NOT NULL,
                    due_at TEXT NOT NULL,
                    reminded_24h INTEGER DEFAULT 0,
                    reminded_1h INTEGER DEFAULT 0,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.commit()

    def add_deadline(self, user_id: int, title: str, due_at: str) -> int:
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO deadlines (user_id, title, due_at) VALUES (?, ?, ?)",
                (user_id, title, due_at),
            )
            conn.commit()
            return cur.lastrowid

    def list_deadlines(self, user_id: int) -> List[sqlite3.Row]:
        with self._connect() as conn:
            cur = conn.execute(
                "SELECT id, title, due_at FROM deadlines WHERE user_id = ? ORDER BY due_at ASC",
                (user_id,),
            )
            return cur.fetchall()

    def delete_deadline(self, user_id: int, deadline_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute(
                "DELETE FROM deadlines WHERE id = ? AND user_id = ?",
                (deadline_id, user_id),
            )
            conn.commit()
            return cur.rowcount > 0

    def get_pending_reminders(self) -> List[sqlite3.Row]:
        with self._connect() as conn:
            cur = conn.execute(
                """
                SELECT id, user_id, title, due_at, reminded_24h, reminded_1h
                FROM deadlines
                WHERE reminded_24h = 0 OR reminded_1h = 0
                """
            )
            return cur.fetchall()

    def mark_reminded(self, deadline_id: int, field: str) -> None:
        if field not in ("reminded_24h", "reminded_1h"):
            return
        with self._connect() as conn:
            conn.execute(
                f"UPDATE deadlines SET {field} = 1 WHERE id = ?",
                (deadline_id,),
            )
            conn.commit()
