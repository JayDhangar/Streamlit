import streamlit as st

st.title("History")

if "history" not in st.session_state:
    st.session_state.history = []

name = st.text_input("Enter a name:")

if st.button("Submit"):
 
    greeting = f"Hi {name}"
    st.success(greeting)
    st.session_state.history.append(greeting)

if st.session_state.history:
    st.subheader("Greeting History")
    for i, msg in enumerate(st.session_state.history, start=1):
        st.write(f"{i}. {msg}")
