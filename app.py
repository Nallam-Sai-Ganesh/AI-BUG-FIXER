import os
from dotenv import load_dotenv
import streamlit as st
from langchain_mistralai import ChatMistralAI

# Load API key
load_dotenv()

# Page Config
st.set_page_config(
    page_title="AI Bug Fixer",
    page_icon="🐞",
    layout="wide"
)

# LLM
llm = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0.2,
    api_key=os.getenv("MISTRAL_API_KEY")
)

# Header
st.title("🐞 AI Bug Fixer")
st.markdown("Paste your code and get bug analysis, explanations, and fixes.")

# Language Selection
language = st.selectbox(
    "Programming Language",
    ["Python", "Java", "JavaScript", "C++", "Other"]
)

# Code Input
code = st.text_area(
    "Paste Your Code",
    height=300,
    placeholder="Paste your code here..."
)

# Analyze Button
if st.button("Analyze Code"):

    if not code.strip():
        st.warning("Please enter some code.")
        st.stop()

    prompt = f"""
You are a senior software engineer.

Programming Language: {language}

Analyze the code thoroughly.

Return the response in this format:

### Error/Bug
...

### Explanation
...

### Required Fix
...

### Corrected Code
...

Code:
{code}
"""

    with st.spinner("Analyzing code..."):
        response = llm.invoke(prompt)

    st.success("Analysis Complete")

    st.markdown(response.content)