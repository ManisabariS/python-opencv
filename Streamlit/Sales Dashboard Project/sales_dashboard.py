import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import time

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Real-Time Sales Dashboard")

# ----------- Auto Refresh -----------

refresh_interval = st.sidebar.slider("Refresh interval (seconds)", 5, 60, 10)

# ----------- Cached Data Loader -----------

@st.cache_data(ttl=refresh_interval)
def load_data():
    # Replace this with API/DB call for real-time
    df = pd.read_csv("sales.csv")
    return df

df = load_data()

# ----------- Sidebar Filters -----------

st.sidebar.header("Filter Data")

region = st.sidebar.selectbox(
    "Select Region",
    df["Region"].unique()
)

filtered_df = df[df["Region"] == region]

# ----------- KPI Cards -----------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
avg_sales = filtered_df["Sales"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"{total_sales}")
col2.metric("Total Profit", f"{total_profit}")
col3.metric("Average Sales", f"{round(avg_sales,2)}")

st.divider()

# ----------- Chart -----------

st.subheader("Sales by Category")

chart_data = filtered_df.groupby("Category")["Sales"].sum()

fig, ax = plt.subplots()
chart_data.plot(kind="bar", ax=ax)
st.pyplot(fig)

# ----------- Data Table -----------

st.subheader("Filtered Data")
st.dataframe(filtered_df)

# ----------- Download Button -----------

csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    "Download Data",
    csv,
    "filtered_sales.csv",
    "text/csv"
)

# ----------- Auto Refresh Trigger -----------

st.caption(f"Last updated: {time.strftime('%H:%M:%S')}")

time.sleep(refresh_interval)
st.rerun()