from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
from analytics import filter_expenses, budget_status, category_totals, largest_expenses
st.set_page_config(page_title="Expense Tracker",layout="wide")
st.title("Personal Expense Tracker & Budget Dashboard")
st.caption("Project 9 · Synthetic INR data")
root=Path(__file__).resolve().parents[1]
path=root/"data/clean/expenses_clean.csv"
if not path.exists():
    st.error("Generate and clean the sample data first.");st.stop()
df=pd.read_csv(path)
months=st.sidebar.multiselect("Months",sorted(df.month.unique()),default=sorted(df.month.unique()))
cats=st.sidebar.multiselect("Categories",sorted(df.category.unique()),default=sorted(df.category.unique()))
budget=st.sidebar.number_input("Monthly budget",min_value=0,value=20000)
f=filter_expenses(df, months, cats)
a,b,c=st.columns(3)
a.metric("Net spend",f"₹{f.signed_amount.sum():,.2f}")
b.metric("Refunds",f"₹{f.loc[f.entry_type.eq('refund'),'amount'].sum():,.2f}")
c.metric("Transactions",len(f))
m=f.groupby("month").signed_amount.sum().reindex(months,fill_value=0).rename("net").reset_index()
m=budget_status(m.rename(columns={"net":"net_expense"}), budget).rename(columns={"net_expense":"net"})
st.plotly_chart(px.bar(m,x="month",y=["net","budget"],barmode="group"))
st.plotly_chart(px.bar(category_totals(f),x="category",y="net_expense"))
st.dataframe(m);st.dataframe(f)
st.download_button("Export CSV",f.to_csv(index=False),"expenses.csv")

st.subheader("Largest expenses in selection")
st.dataframe(largest_expenses(f))
