import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Sales Data Dashboard")

# Upload CSV
file = st.file_uploader("Upload CSV File", type=["csv"])

if file is not None:
    df = pd.read_csv(file)

    st.subheader("Raw Data")
    st.dataframe(df)

    # Column selector
    column = st.selectbox("Select Column for Analysis", df.columns)

    st.subheader("Statistics")
    st.write(df[column].describe())

    # Plot
    st.subheader("Chart")
    fig, ax = plt.subplots()
    df[column].value_counts().plot(kind="bar", ax=ax)
    st.pyplot(fig)

else:
    st.info("Please upload a CSV file")