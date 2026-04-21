import streamlit as st
import pandas as pd

def load_data():
    file = st.file_uploader("Upload CSV", type=["csv"])

    if file:
        df = pd.read_csv(file)
        st.dataframe(df.head())
        return df

    return None