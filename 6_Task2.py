import streamlit as st
import pandas as pd

# st.set_page_config(page_title="CSV Summary App", layout="wide")

st.title("CSV file to summery")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

df = pd.read_csv(uploaded_file)
st.success("CSV file uploaded ")

st.subheader("Dataset Preview")
st.dataframe(df)

#st.write(df.shape)

st.subheader("Dataset Shape")
st.write(f"Rows: {df.shape[0]}")
st.write(f"Columns: {df.shape[1]}")

st.subheader("Column Data Types")
st.write(df.dtypes)

st.subheader("Summary Statistics")
st.dataframe(df.describe())


    
    