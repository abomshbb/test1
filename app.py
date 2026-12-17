import os
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Abdullah - Orders & Deliveries Dashboard", layout="wide")
st.title("Orders & Deliveries Dashboard — Abdullah")

csv_file = (
    "orders.csv"
    if os.path.exists("orders.csv")
    else ("deliveries.csv" if os.path.exists("deliveries.csv") else None)
)

if csv_file is None:
    st.error("Could not find orders.csv or deliveries.csv next to app.py.")
    st.stop()

df = pd.read_csv(csv_file)

st.subheader("Dataset Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Rows", len(df))
col2.metric("Columns", len(df.columns))
col3.metric("Missing Values", int(df.isna().sum().sum()))

cat_cols = df.select_dtypes(include=["object", "category", "string"]).columns.tolist()
filtered_df = df.copy()

if cat_cols:
    selected_col = st.selectbox("Filter by column", ["All"] + cat_cols)
    if selected_col != "All":
        unique_vals = ["All"] + sorted(
            filtered_df[selected_col].dropna().astype(str).unique().tolist()
        )
        selected_val = st.selectbox(f"Select value from {selected_col}", unique_vals)
        if selected_val != "All":
            filtered_df = filtered_df[
                filtered_df[selected_col].astype(str) == selected_val
            ]

st.subheader("Data Table")
st.dataframe(filtered_df, use_container_width=True)

num_cols = filtered_df.select_dtypes(include=["number"]).columns.tolist()
if num_cols:
    selected_num = st.selectbox("Select numeric column for chart", num_cols)
    st.subheader(f"Chart: {selected_num}")
    st.bar_chart(filtered_df[selected_num])
