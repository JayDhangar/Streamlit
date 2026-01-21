import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="Hugging Face Text Generator")

st.title("Text Generation")
st.write("Generate text using a Hugging Face model")

@st.cache_resource  # created a decorator to stop running continously (load only once)and reopening it with cache data
def load_model():
    return pipeline("text-generation", model="gpt2")
generator = load_model()

prompt = st.text_area("Enter prompt", height=10)

max_length = st.slider("Max length of generated text", 50, 300)

st.warning("Please enter a prompt.")
if st.button("Generate"):
    output = generator(prompt,temperature=0.7)
    st.subheader("Generated Text")
    st.write(output[0]["generated_text"])


