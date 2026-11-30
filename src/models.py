from sqlalchemy import Column, String, Float
from database import Base


class Expense(Base):
    __tablename__ = "expenses"

    id = Column(String, primary_key=True)
    title = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String, nullable=False)
    date = Column(String, nullable=False)
    currency = Column(String, nullable=False, default="BYN")
