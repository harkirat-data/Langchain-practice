from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

llm = ChatOllama(
    model="gemma2:2b",
    reasoning=False
)


class Facts(BaseModel):
    fact_1: str = Field(description="Fact 1 about the topic")
    fact_2: str = Field(description="Fact 2 about the topic")
    fact_3: str = Field(description="Fact 3 about the topic")


parser = PydanticOutputParser(pydantic_object=Facts)

template = PromptTemplate(
    template=(
        "Give 3 facts about {topic}. Return only a JSON object with fact_1, "
        "fact_2, and fact_3 as keys, each containing a factual sentence. "
        "Do not return the JSON schema itself.\n{format_instructions}"
    ),
    input_variables=["topic"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

chain = template | llm | parser
result = chain.invoke({"topic": "black hole"})
print(result)
