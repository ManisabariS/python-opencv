import pandas as pd
import numpy as np
import streamlit as st
# data = pd.DataFrame(
#     np.random.randn(20,3),
#     columns=["Sales","Profit","Users"]
# )
#
# st.line_chart(data)
# st.area_chart(data[["Sales","Profit"]])
# import matplotlib.pyplot as plt
#
# fig, ax = plt.subplots()
#
# data["Sales"].plot(kind="hist", ax=ax)
#
# st.pyplot(fig)
#
# col1, col2, col3 = st.columns(3)
#
# with col1:
#     st.metric("Sales", 5000)
#
# with col2:
#     st.metric("Users", 1200)
#
# with col3:
#     st.metric("Profit", 800)

text = "Hello Sabari"

st.download_button(
    "Download Text",
    data=text,
    file_name="hello.txt",
    mime="text/plain"
)