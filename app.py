import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Sales Dashboard", layout="wide")

# Load data with absolute path & graceful error handling
@st.cache_data
def load_data():
    csv_path = os.path.join(os.path.dirname(__file__), "data", "sales_data.csv")
    if not os.path.exists(csv_path):
        st.error("❌ Sales data file not found! Please generate data using `generate_data.py`.")
        return pd.DataFrame()  # Return empty DF to avoid crash
    return pd.read_csv(csv_path, parse_dates=["Date"])

df = load_data()

if df.empty:
    st.stop()  # Stop execution if no data

# -------------------------
# Sidebar Filters
# -------------------------
st.sidebar.header("🔹 Filter Data")
region = st.sidebar.multiselect("Select Region", options=df["Region"].unique(), default=df["Region"].unique())
product = st.sidebar.multiselect("Select Product", options=df["Product"].unique(), default=df["Product"].unique())

# Apply filters
filtered_df = df[(df["Region"].isin(region)) & (df["Product"].isin(product))]

# -------------------------
# KPI Metrics
# -------------------------
st.title("📊 Sales Dashboard")
st.markdown("### Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${filtered_df['TotalSales'].sum():,.0f}")
col2.metric("Average Order Value", f"${filtered_df['TotalSales'].mean():,.2f}")
col3.metric("Total Transactions", len(filtered_df))

st.divider()

# -------------------------
# Visualizations
# -------------------------
# 1. Sales by Product
st.subheader("Sales by Product")
fig_product = px.bar(
    filtered_df.groupby("Product")["TotalSales"].sum().reset_index(),
    x="Product", y="TotalSales", color="Product", title="Sales by Product"
)
st.plotly_chart(fig_product, use_container_width=True)

# 2. Monthly Sales Trend
st.subheader("Monthly Sales Trend")
filtered_df["Month"] = filtered_df["Date"].dt.to_period("M").astype(str)
fig_trend = px.line(
    filtered_df.groupby("Month")["TotalSales"].sum().reset_index(),
    x="Month", y="TotalSales", title="Monthly Sales Trend"
)
st.plotly_chart(fig_trend, use_container_width=True)

# 3. Regional Distribution (Pie Chart)
st.subheader("Regional Sales Distribution")
fig_region = px.pie(
    filtered_df.groupby("Region")["TotalSales"].sum().reset_index(),
    names="Region", values="TotalSales", title="Sales by Region"
)
st.plotly_chart(fig_region, use_container_width=True)