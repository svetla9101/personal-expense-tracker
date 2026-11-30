import uuid
from typing import List

from src.models import Expense
from src.repository import Repository


class ExpenseService:
    def __init__(self, repository: Repository):
        self.repository = repository

    def add_expense(self, title: str, amount: float, category: str, date_str: str, currency: str = "BYN") -> Expense:
        expense = Expense(id=str(uuid.uuid4()), title=title, amount=amount, category=category, date=date_str, currency=currency)
        expenses = self.repository.load()
        expenses.append(expense)
        self.repository.save(expenses)
        return expense

    def list_expenses(self) -> List[Expense]:
        return self.repository.load()

    def delete_expense(self, expense_id: str) -> bool:
        expenses = self.repository.load()
        filtered = [e for e in expenses if e.id != expense_id]
        if len(filtered) == len(expenses):
            return False
        self.repository.save(filtered)
        return True

    def total_amount(self) -> float:
        return sum(e.amount for e in self.repository.load())

    def total_by_currency(self) -> dict:
        totals = {}
        for expense in self.repository.load():
            currency = expense.currency
            totals[currency] = totals.get(currency, 0.0) + expense.amount
        return totals
