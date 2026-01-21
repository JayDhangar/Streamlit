import streamlit as st

st.title("Hello AI")
name = st.text_input("Enter a name :")

if st.button("Submit"):
    st.success(f"hi {name}")

