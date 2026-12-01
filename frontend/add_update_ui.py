import streamlit as st
import requests
from datetime import datetime

API_URL = "http://localhost:8080"


def add_update_tab():
    selected_date = st.date_input("Enter the date", datetime(2024, 8, 1), label_visibility="collapsed")
    response = requests.get(f"{API_URL}/expenses/{selected_date}")
    if response.status_code == 200 and response.text.strip():
        existing_expenses = response.json()
    else:
        existing_expenses = []
        st.warning(f"Could not load existing expenses (HTTP {response.status_code}): {response.text}")

    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]

    with st.form("expense_form"):
        col1, col2, col3 = st.columns(3)
        col1.text("Amount")
        col2.text("Category")
        col3.text("Notes")

        expenses = []
        for i in range(5):
            expense = existing_expenses[i] if i < len(existing_expenses) else {
                "amount": 0.0,
                "category": "Shopping",
                "notes": ""
            }

            col1, col2, col3 = st.columns(3)
            amount_input = col1.number_input(
                "Amount",
                min_value=0.0,
                value=float(expense["amount"]),
                key=f"amount_input{i}{selected_date}",
                label_visibility="collapsed"
            )

            safe_category = expense["category"] if expense["category"] in categories else "Shopping"
            category_input = col2.selectbox(
                "Category",
                categories,
                index=categories.index(safe_category),
                key=f"category_input{i}{selected_date}",
                label_visibility="collapsed"
            )

            notes_input = col3.text_input(
                "Notes",
                value=expense["notes"] or "",
                key=f"notes_input{i}{selected_date}",
                label_visibility="collapsed"
            )

            expenses.append({
                "amount": amount_input,
                "category": category_input,
                "notes": notes_input
            })

        submit_button = st.form_submit_button()
        if submit_button:
            filtered_expenses = [expense for expense in expenses if expense["amount"] > 0]

            save_response = requests.post(f"{API_URL}/expenses/{selected_date}", json=filtered_expenses)
            if save_response.status_code == 200:
                st.success("Expenses updated successfully!")
            else:
                st.error("Failed to update expenses.")

