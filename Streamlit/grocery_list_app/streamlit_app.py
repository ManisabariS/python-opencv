import streamlit as st
from datetime import datetime

st.set_page_config(layout="wide")

# Dummy storage (replace with Firebase)
if "grocery_list" not in st.session_state:
    st.session_state.grocery_list = []

# Suggestions
products = ["Rice", "Idli Rice", "Dosa Batter", "Toor Dal", "Urad Dal",
            "Coconut Oil", "Groundnut Oil", "Rava", "Jaggery"]

st.title("🛒 Smart Grocery App")

# Input
name = st.text_input("Enter Item")

# Suggestions filter
filtered = [p for p in products if name.lower() in p.lower()]

if filtered:
    st.write("Suggestions:")
    for item in filtered:
        if st.button(item):
            name = item

# Quantity buttons
col1, col2, col3, col4, col5 = st.columns(5)
qty = ""

if col1.button("50g"): qty = "50g"
if col2.button("100g"): qty = "100g"
if col3.button("250g"): qty = "250g"
if col4.button("500g"): qty = "500g"
if col5.button("1kg"): qty = "1kg"

custom_qty = st.text_input("Custom Quantity")

final_qty = custom_qty if custom_qty else qty

# Add item
if st.button("Add Item"):
    st.session_state.grocery_list.append({
        "name": name,
        "qty": final_qty,
        "time": datetime.now().strftime("%d %b %I:%M %p")
    })

# Display list
st.subheader("Your Grocery List")

for i, item in enumerate(st.session_state.grocery_list):
    with st.expander(f"{item['name']} - {item['qty']}"):
        st.write(f"Added: {item['time']}")
        if st.button("Delete", key=i):
            st.session_state.grocery_list.pop(i)
            st.rerun()