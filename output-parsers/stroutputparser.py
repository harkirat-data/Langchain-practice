from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatOllama(
    model="gemma2:2b",
    reasoning=False
)

template1 = PromptTemplate(
    template = "Write a detailed report on {topic}",
    input_variables = ['topic']
)
template2 = PromptTemplate(
    template = "Write a 5 lines summary on the following text.\n{text}",
    input_variables = ['text']
)

parser = StrOutputParser()

chain = template1 | llm | parser | template2 | llm | parser

result = chain.invoke({'topic':'black hole'})

print(result)
