import sqlite3
from pathlib import Path
from typing import List

from src.models import Expense


class Storage:
    def __init__(self, db_path: str = "data/expenses.db"):
        self.db_path = Path(db_path)
        self._init_db()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with self._get_connection() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS expenses (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    amount REAL NOT NULL,
                    category TEXT NOT NULL,
                    date TEXT NOT NULL,
                    currency TEXT NOT NULL DEFAULT 'BYN'
                )
                """
            )
            conn.commit()

    def load(self) -> List[Expense]:
        with self._get_connection() as conn:
            cursor = conn.execute(
                "SELECT id, title, amount, category, date, currency FROM expenses"
            )
            rows = cursor.fetchall()
        return [
            Expense(id=r[0], title=r[1], amount=r[2], category=r[3], date=r[4], currency=r[5])
            for r in rows
        ]

    def save(self, expenses: List[Expense]) -> None:
        with self._get_connection() as conn:
            conn.execute("DELETE FROM expenses")
            conn.executemany(
                "INSERT INTO expenses (id, title, amount, category, date, currency) VALUES (?, ?, ?, ?, ?, ?)",
                [(e.id, e.title, e.amount, e.category, e.date, e.currency) for e in expenses],
            )
            conn.commit()
