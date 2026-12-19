from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableParallel, RunnableSequence, RunnablePassthrough,RunnableLambda, RunnableBranch

load_dotenv()

prompt1 = PromptTemplate(
    template = 'write a detailed report on {topic}',
    input_variables = ['topic']
)

prompt2 = PromptTemplate(
    template = 'summarize the following text \n {text}',
    input_variables = ['text']
)

model = ChatOllama(
    model = "gemma2:2b",
    reasoning = False
)

parser = StrOutputParser()

report_gen_chain = RunnableSequence(prompt1, model , parser)

branch_chain = RunnableBranch(

    (lambda x: len(x.split())>500 , RunnableSequence(prompt2, model, parser)),
    RunnablePassthrough #default
)

final_chain = RunnableSequence(report_gen_chain, branch_chain)

print(final_chain.invoke({'topic': 'Cricket'}))