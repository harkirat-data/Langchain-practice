from langchain_ollama import ChatOllama
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template = 'Generate a detailed report on {topic}',
    input_variables = ['topic']    
)
prompt2 = PromptTemplate(
    template = 'Generate a 5pointer summary from the follwing text \n {text}',
    input_variables = ['text']    
)

model = ChatOllama(
    model = "gemma2:2b",
    reasoning=False
)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic':'cricket'})

print(result)

chain.get_graph().print_ascii()