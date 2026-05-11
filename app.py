import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

st.set_page_config(page_title="Afficionado Coffee Forecast", layout="wide")

df = pd.read_excel('coffee_data.xlsx')
df['revenue'] = df['transaction_qty'] * df['unit_price']
df['hour'] = df['transaction_time'].apply(lambda x: x.hour)

st.title("Afficionado Coffee Roasters — Sales Dashboard")

# Sidebar
store = st.sidebar.selectbox("Select Store", ["All"] + list(df['store_location'].unique()))

if store != "All":
    df = df[df['store_location'] == store]

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"${df['revenue'].sum():,.0f}")
col2.metric("Total Transactions", f"{len(df):,}")
col3.metric("Avg Order Value", f"${df['revenue'].mean():.2f}")

# Hourly chart
st.subheader("Revenue by Hour")
hourly = df.groupby('hour')['revenue'].sum()
st.bar_chart(hourly)

# Category chart
st.subheader("Revenue by Product Category")
cat = df.groupby('product_category')['revenue'].sum().sort_values(ascending=False)
st.bar_chart(cat)

# Heatmap
st.subheader("Hourly Heatmap by Store")
pivot = df.groupby(['store_location', 'hour'])['revenue'].sum().unstack()
fig, ax = plt.subplots(figsize=(12, 4))
sns.heatmap(pivot, cmap='YlOrRd', ax=ax)
st.pyplot(fig)