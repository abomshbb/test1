import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.title("TechMart Sales Dashboard")          # add your name here

df = pd.read_csv("orders.csv")
df["revenue"] = df["quantity"] * df["unit_price"]

# Section A: the city filter
city = st.sidebar.selectbox("City", ["All", "Riyadh", "Jeddah", "Dammam"], index=0)
view = df if city == "All" else df[df["city"] == city]

# Section B: the metrics
c1, c2 = st.columns(2)
c1.metric("Orders", len(view))
c2.metric("Revenue (SAR)", f"{view['revenue'].sum():,.0f}")

st.subheader("Revenue by product")
top = view.groupby("product")["revenue"].sum().sort_values()
fig, ax = plt.subplots()
ax.barh(top.index, top.values)
ax.set_xlabel("Revenue (SAR)")
st.pyplot(fig)
