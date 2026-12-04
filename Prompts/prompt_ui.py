from langchain_ollama import ChatOllama
import streamlit as st
from langchain_core.prompts import PromptTemplate

st.header("Research Tool")

model = ChatOllama(
    model="qwen3.5:4b",
    reasoning=False
)

paper_input = st.selectbox("Select research paper name", ['Attention is all you need','BERT','GPT-3'], index = 0)

style_input = st.selectbox("Select the style", ['Beginner-Friendly', 'Technical', 'Mathematical', 'Code Oriented'], index = 0)

length_input = st.selectbox("Select the length", ["Short (1-2 paragraphs)", "Medium", "Long"], index = 0)


template = load_prompt('template')

if st.button('Summarize'):
    result = model.invoke(prompt)
    st.write(result.content)