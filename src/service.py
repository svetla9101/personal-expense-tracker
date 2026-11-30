import uuid
from typing import List

from src.models import Expense
from src.storage import Storage


class ExpenseService:
    def __init__(self, storage: Storage):
        self.storage = storage

    def add_expense(self, title: str, amount: float, category: str, date_str: str, currency: str = "BYN") -> Expense:
        expense = Expense(id=str(uuid.uuid4()), title=title, amount=amount, category=category, date=date_str, currency=currency)
        expenses = self.storage.load()
        expenses.append(expense)
        self.storage.save(expenses)
        return expense

    def list_expenses(self) -> List[Expense]:
        return self.storage.load()

    def delete_expense(self, expense_id: str) -> bool:
        expenses = self.storage.load()
        filtered = [e for e in expenses if e.id != expense_id]
        if len(filtered) == len(expenses):
            return False
        self.storage.save(filtered)
        return True

    def total_amount(self) -> float:
        return sum(e.amount for e in self.storage.load())
