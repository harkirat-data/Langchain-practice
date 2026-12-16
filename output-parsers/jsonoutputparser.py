from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatOllama(
    model="gemma2:2b",
    reasoning=False
)

parser = JsonOutputParser()


template = PromptTemplate(
    template="Give me 5 facts about {topic} \n{format_instruction}",
    input_variables=['topic'],
    partial_variables={"format_instruction": parser.get_format_instructions()}
)

chain = template | llm | parser
result = chain.invoke({'topic': 'black hole'})
print(result)

