"""Expense Desk: add expenses, see where the money goes, share the link.
A small app to practise deploying: no AI, no key, no secrets.

Run: streamlit run app.py
"""

import csv
import io
from pathlib import Path

import segno
import streamlit as st

CATEGORIES = ["Food", "Office", "Other", "Travel"]

st.set_page_config(page_title="Expense Desk", page_icon="🧾")
st.title("Expense Desk 🧾")
st.caption("Version 1 · made-up data · a reload starts again")

if "rows" not in st.session_state:
    text = Path("expenses.csv").read_text(encoding="utf-8")
    st.session_state["rows"] = [row | {"total": float(row["total"])}
                                for row in csv.DictReader(io.StringIO(text))]

with st.sidebar:
    st.header("Share this app")
    link = st.text_input("Link", value=st.context.url or "")
    if link:
        qr = io.BytesIO()
        segno.make(link).save(qr, kind="png", scale=6)
        st.image(qr.getvalue(), caption="Scan me with your phone")

with st.expander("Add an expense"), st.form("new", clear_on_submit=True, border=False):
    shop = st.text_input("Shop")
    left, middle, right = st.columns(3)
    month = left.selectbox("Month", ["2026-12", "2026-11", "2026-10"])
    category = middle.selectbox("Category", CATEGORIES)
    total = right.number_input("Total", min_value=0.0, step=1.0)
    if st.form_submit_button("Add", type="primary"):
        if shop.strip() and total > 0:
            st.session_state["rows"].append(
                {"month": month, "shop": shop, "category": category, "total": total})
            st.toast(f"Added {shop}", icon="✅")
        else:
            st.error("Type a shop and a total first.")

chosen = st.pills("Show", CATEGORIES, selection_mode="multi", default=CATEGORIES)
rows = [row for row in st.session_state["rows"] if row["category"] in chosen]

left, right = st.columns(2)
left.metric("Total", f"{sum(row['total'] for row in rows):,.2f}", border=True)
right.metric("Expenses", len(rows), border=True)

if rows:
    st.bar_chart(rows, x="month", y="total", color="category")
    st.dataframe(rows, hide_index=True)
else:
    st.info("Nothing to show: pick a category.")
