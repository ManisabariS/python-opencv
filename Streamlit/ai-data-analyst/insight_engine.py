import streamlit as st

def generate_insight(series):

    top = series.idxmax()
    value = series.max()

    st.success(f"Top region is {top} with sales {value}")