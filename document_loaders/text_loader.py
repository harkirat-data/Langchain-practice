from pathlib import Path
from langchain_community.document_loaders import TextLoader
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOllama(
    model = "gemma2:2b",
    reasoning = False
)

prompt = PromptTemplate(
    template = "Write a summary for the following poem - \n {poem}",
    input_variables= ['poem']
)

parser = StrOutputParser()

loader = TextLoader(file_path=Path(__file__).with_name("document.txt"), encoding='utf-8')
docs = loader.load()
print(docs)
print(len(docs))
print(docs[0].metadata)

chain = prompt | model | parser

result = chain.invoke({'poem': docs[0].page_content})
print(result)