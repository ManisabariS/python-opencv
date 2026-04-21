import streamlit as st
from PIL import Image
import pandas as pd
import numpy as np
import time

st.title("Welvision Innovations")

st.text("Welvision Innovations Private Limited is an active Indian private company incorporated on 18 October 2018 and registered with the Registrar of Companies, Coimbatore. The company operates mainly in the information technology and special-purpose machinery / inspection solutions sector, providing technology-based industrial and engineering services.")
st.text("It is classified as a micro enterprise and focuses on areas such as IT consulting, manufacturing of specialized machinery, and innovation-driven industrial solutions. The company’s registered office is located on Dr. Nanjappa Road, Coimbatore, Tamil Nadu.")
st.header("Special Purpose Machines:")
st.subheader("1. Manual inspection machine")
st.text("A manual inspection machine requires human operators to visually check products or components for defects, damage, or quality issues. The accuracy depends on the skill, experience, and concentration of the inspector. It is usually low-cost and flexible but can be slower and prone to human error during long working hours.")
st.subheader("2. Auto visual inspection machine")
st.text("An automatic visual inspection machine uses cameras, sensors, and programmed logic to inspect products without continuous human involvement. It can quickly detect defects such as scratches, missing parts, or incorrect dimensions. This system improves inspection speed, consistency, and productivity compared to manual inspection.")
st.subheader("3. Ai based advanced inspection machine")
st.text("An AI-based advanced inspection machine uses artificial intelligence and machine learning algorithms to analyze images or data and identify complex or subtle defects. It can learn from past inspection results, adapt to variations, and improve accuracy over time. This type of system offers high precision, real-time decision making, and supports smart manufacturing or Industry 4.0 environments.")
st.success("Success")

st.info("Information")

st.warning("Warning")

st.error("Error")

exp = ZeroDivisionError("Trying to divide by Zero")
st.exception(exp)

st.write("Text with write")

# Writing python inbuilt function range()
st.write(range(10))

img = Image.open("wipl.png") # Open the image file
st.image(img, width=800) # Display the image with a specified width


st.markdown("WIPL:")
if st.checkbox("Show/Hide"):
    st.text("We are Hiring Engineers Now")

    # Create a text input box with a default placeholder
    name = st.text_input("Enter your name", "Type here...")

    # Display the name after clicking the Submit button
    if st.button("Submit"):
        result = name.title()  # Capitalize the first letter of each word
        st.success(result)
    # Create a slider to select a level between 1 and 5
    age = st.slider("Choose a age", min_value=18, max_value=100)

    # Display the selected level
    st.write(f"Selected level: {age}")
    # Create a radio button to select gender
    status = st.radio("Select Gender:", ['Male', 'Female'])

    # Display the selected option using success message
    if status == 'Male':
        st.success("Male")
    else:
        st.success("Female")


    # Create a dropdown menu for selecting a hobby
    role = st.selectbox("Select a Role:", ['Software Engineer', 'Mechanical Engineer', 'Electrical Engineer'])

    # Display the selected hobby
    st.write("Your role is:", role)

    # Create a multiselect box for choosing hobbies
    hobbies = st.multiselect("Select Your Hobbies:", ['Dancing', 'Reading', 'Sports'])

    # Display the number of selected hobbies
    st.write("You selected", len(hobbies), "hobbies")

    # A simple button that does nothing
    if  st.button("send"):
       st.text("Form submitted!")

    # A button that displays text when clicked
    if st.button("About"):
        st.text("Refer https://wipl/careers for more details")


#pandas

st.write("Here's our first attempt at using data to create a table:")
st.write(pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
}))

#numpy
dataframe = np.random.randn(10, 20)
st.dataframe(dataframe)

#both
dataframe = pd.DataFrame(
    np.random.randn(10, 20),
    columns=('col %d' % i for i in range(20)))

st.dataframe(dataframe.style.highlight_max(axis=0))

# Line chart
chart_data = pd.DataFrame(
     np.random.randn(20, 3),
     columns=['a', 'b', 'c'])

st.line_chart(chart_data)

#plot a map

map_data = pd.DataFrame(
    np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4],
    columns=['lat', 'lon'])

st.map(map_data)

x = st.slider('x')  # 👈 this is a widget
st.write(x, 'squared is', x * x)


# Add a selectbox to the sidebar:
add_selectbox = st.sidebar.selectbox(
    'How would you like to be contacted?',
    ('Email', 'Home phone', 'Mobile phone')
)

# Add a slider to the sidebar:
add_slider = st.sidebar.slider(
    'Select a range of values',
    0.0, 100.0, (25.0, 75.0)
)

left_column, right_column = st.columns(2)
# You can use a column just like st.sidebar:
left_column.button('Press me!')

# Or even better, call Streamlit functions inside a "with" block:
with right_column:
    chosen = st.radio(
        'Sorting hat',
        ("Gryffindor", "Ravenclaw", "Hufflepuff", "Slytherin"))
    st.write(f"You are in {chosen} house!")


'Starting a long computation...'

# Add a placeholder
latest_iteration = st.empty()
bar = st.progress(0)

for i in range(100):
  # Update the progress bar with each iteration.
  latest_iteration.text(f'Iteration {i+1}')
  bar.progress(i + 1)
  time.sleep(0.1)

'...and now we\'re done!'