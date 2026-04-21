import streamlit as st
from data_loader import load_data
from query_parser import handle_query

st.title("🤖 AI Data Analyst")

df = load_data()

if df is not None:
    query = st.text_input("Ask question")

    if query:
        handle_query(df, query)