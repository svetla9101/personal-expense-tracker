from typing import List

from sqlalchemy.orm import Session

from database import SessionLocal
from src.models import Expense


class Repository:
    def __init__(self, db_path: str = "data/expenses.db"):
        self.db_path = db_path

    def _get_session(self) -> Session:
        return SessionLocal()

    def load(self) -> List[Expense]:
        session = self._get_session()
        try:
            expenses = session.query(Expense).all()
            # Загружаем все атрибуты пока сессия открыта
            for e in expenses:
                _ = e.id, e.title, e.amount, e.category, e.date, e.currency
            session.expunge_all()
            return expenses
        finally:
            session.close()

    def save(self, expenses: List[Expense]) -> None:
        session = self._get_session()
        try:
            session.query(Expense).delete()
            for expense in expenses:
                session.merge(expense)
            session.commit()
        finally:
            session.close()

    def add(self, expense: Expense) -> None:
        session = self._get_session()
        try:
            session.add(expense)
            session.commit()
        finally:
            session.close()

    def delete(self, expense_id: str) -> bool:
        session = self._get_session()
        try:
            expense = (
                session.query(Expense).filter(Expense.id == expense_id).first()
            )
            if expense:
                session.delete(expense)
                session.commit()
                return True
            return False
        finally:
            session.close()
