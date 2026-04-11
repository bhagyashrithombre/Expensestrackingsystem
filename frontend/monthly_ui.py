import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8080"


def monthly_tab():
    year = st.number_input("Select Year", min_value=2000, max_value=2100, value=2024)

    if st.button("Get Monthly Breakdown"):
        response = requests.post(f"{API_URL}/analytics/monthly/", json={"year": int(year)})
        data = response.json()

        df = pd.DataFrame(data)
        df["month"] = pd.to_datetime(df["month"], format="%m").dt.strftime("%b")

        pivot = df.pivot_table(index="month", columns="category", values="total", aggfunc="sum").fillna(0)
        pivot["Total"] = pivot.sum(axis=1)  # Add month-wise total column

        st.title("Monthly Expense Breakdown")
        st.bar_chart(pivot.drop(columns="Total"))  # Exclude Total from chart
        st.table(pivot.style.format("{:,.0f}"))