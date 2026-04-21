import streamlit as st
import matplotlib.pyplot as plt

def create_chart(series):

    fig, ax = plt.subplots(figsize=(10,5))
    series.plot(kind="bar", ax=ax)

    st.pyplot(fig)