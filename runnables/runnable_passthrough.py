from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableParallel, RunnableSequence, RunnablePassthrough

load_dotenv()

RunnablePassthrough = RunnablePassthrough()

model = ChatOllama(
    model = "gemma2:2b",
    reasoning = False
)

prompt1 = PromptTemplate(
    template = 'generate a joke about {topic}',
    input_variables = ['topic']
)

prompt2 = PromptTemplate(
    template = 'explain the joke {text}',
    input_variables = ['text']
)

parser = StrOutputParser ()

joke_gen_chain = RunnablePassthrough(prompt1, model, parser)


parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnablePassthrough(prompt2 ,model, parser)
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

final_chain.invoke({'topic': 'cricket'})