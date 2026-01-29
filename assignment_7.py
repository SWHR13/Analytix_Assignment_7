import streamlit as st
import pandas as pd

# 1. Text Component
st.title("Assignment 07 – Streamlit Portal")
st.subheader("Welcome to My Streamlit Application")
st.write("This portal demonstrates 6 different Streamlit components.")

# 2. Text Input Component
name = st.text_input("Enter your name")

# 3. Selection Component
course = st.selectbox(
    "Select your course",
    ["Artificial Intelligence", "Data Science", "Computer Science"]
)

# 4. Slider Component
rating = st.slider("Rate this portal", 1, 10)

# 5. Button Component
if st.button("Submit"):
    st.success(f"Hello {name}! You selected {course} and rated {rating}/10")

# 6. Data Display Component
data = {
    "Technology": ["AI", "Data Science", "Web Development"],
    "Popularity": [90, 85, 80]
}

df = pd.DataFrame(data)
st.table(df)
