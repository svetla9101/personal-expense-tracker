from dataclasses import dataclass, asdict
from datetime import date
from typing import Optional


@dataclass
class Expense:
    id: Optional[str]
    title: str
    amount: float
    category: str
    date: str
    currency: str = "BYN"

    def to_dict(self) -> dict:
        return asdict(self)
