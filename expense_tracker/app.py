import streamlit as st
import pandas as pd
from tracker import add_entry, get_summary, monthly_summary
from storage import read_records

st.set_page_config(page_title="Expense Tracker", layout="centered")

st.title("💰 Expense Tracker Dashboard")

# 📂 Load Data
records = read_records()
df = pd.DataFrame(records)

if not df.empty:
    df["amount"] = df["amount"].astype(float)

# 📊 Sidebar Menu
menu = st.sidebar.selectbox(
    "Select Option",
    ["Add Entry", "View Records", "Summary", "Charts"]
)

# ➕ Add Entry
if menu == "Add Entry":
    st.header("➕ Add New Entry")

    entry_type = st.selectbox("Type", ["income", "expense"])

    if entry_type == "income":
        categories = ["Salary", "Freelance", "Business"]
    else:
        categories = ["Food", "Transport", "Shopping", "Bills"]

    category = st.selectbox("Category", categories)
    amount = st.number_input("Amount", min_value=0.0)

    if st.button("Add"):
        add_entry(entry_type, category, amount)
        st.success("Entry added successfully!")

# 📋 View Records
elif menu == "View Records":
    st.header("📋 All Transactions")

    if df.empty:
        st.warning("No data available")
    else:
        st.dataframe(df)

# 📊 Summary
elif menu == "Summary":
    st.header("📊 Summary")

    income, expense, balance = get_summary()

    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Income", income)
    col2.metric("💸 Expense", expense)
    col3.metric("📈 Balance", balance)

# 📈 Charts
elif menu == "Charts":
    st.header("📈 Expense Analysis")

    if df.empty:
        st.warning("No data to show")
    else:
        expense_df = df[df["type"] == "expense"]

        if expense_df.empty:
            st.warning("No expense data")
        else:
            category_data = expense_df.groupby("category")["amount"].sum()

            st.bar_chart(category_data)

            st.subheader("Pie Chart")
            st.write(category_data)