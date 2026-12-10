from pathlib import Path
from langchain_ollama import ChatOllama
import streamlit as st
from langchain_core.prompts import load_prompt

st.header("Research Tool")

model = ChatOllama(
    model="gemma2:2b",
    reasoning=False
)

paper_input = st.selectbox("Select research paper name", ['Attention is all you need', 'BERT', 'GPT-3'], index=0)

style_input = st.selectbox("Select the style", ['Beginner-Friendly', 'Technical', 'Mathematical', 'Code Oriented'], index=0)

length_input = st.selectbox("Select the length", ["Short (1-2 paragraphs)", "Medium", "Long"], index=0)

template = load_prompt(Path(__file__).with_name("template.json"))

if st.button('Summarize'):
    chain = template | model
    result = chain.invoke({
        'paper_input': paper_input,
        'style_input': style_input,
        'length_input': length_input
    })
    with st.spinner("Generating summary..."):
        st.write(result.content)
