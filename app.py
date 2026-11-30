import streamlit as st

from src.service import ExpenseService
from src.repository import Repository


st.set_page_config(page_title="Expense Tracker", page_icon="💸", layout="wide")

st.title("💸 Personal Expense Tracker")

repository = Repository()
service = ExpenseService(repository)

st.subheader("Add Expense")
with st.form("add_expense_form", clear_on_submit=True):
    col1, col2, col3 = st.columns([3, 2, 2])
    with col1:
        title = st.text_input("Title")
    with col2:
        amount = st.number_input("Amount", min_value=0.0, step=0.01, format="%.2f")
    with col3:
        currency = st.selectbox("Currency", ["BYN", "RUB", "USD", "EUR"], index=0)

    col4, col5, col6 = st.columns([3, 2, 2])
    with col4:
        category = st.selectbox("Category", ["Groceries", "Transport", "Entertainment", "Health", "Marketplace", "Clothing", "Footwear", "Other"])
    with col5:
        expense_date = st.date_input("Date")
    with col6:
        submitted = st.form_submit_button("Add Expense", use_container_width=True)

    if submitted:
        if not title:
            st.error("Please enter an expense title")
        elif amount <= 0:
            st.error("Amount must be greater than zero")
        else:
            service.add_expense(
                title=title,
                amount=amount,
                category=category,
                date_str=str(expense_date),
                currency=currency,
            )
            st.success("Expense added")
            st.rerun()

st.divider()

st.subheader("Expense List")
expenses = service.list_expenses()

if expenses:
    h1, h2, h3, h4, h5, h6 = st.columns([3, 2, 2, 2, 1.5, 1])
    with h1:
        st.write("**Title**")
    with h2:
        st.write("**Amount**")
    with h3:
        st.write("**Currency**")
    with h4:
        st.write("**Category**")
    with h5:
        st.write("**Date**")
    with h6:
        st.write("**Action**")

    st.divider()

    for expense in expenses:
        col1, col2, col3, col4, col5, col6 = st.columns([3, 2, 2, 2, 1.5, 1])
        with col1:
            st.write(expense.title)
        with col2:
            st.write(f"{expense.amount:.2f}")
        with col3:
            st.write(expense.currency)
        with col4:
            st.write(expense.category)
        with col5:
            st.write(expense.date)
        with col6:
            if st.button("Delete", key=f"delete_{expense.id}"):
                service.delete_expense(expense.id)
                st.success("Record deleted")
                st.rerun()

    st.divider()
    st.subheader("Total Amount")
    totals = service.total_by_currency()
    for currency, amount in sorted(totals.items()):
        st.write(f"{currency}: {amount:.2f}")
else:
    st.info("No expenses yet")
