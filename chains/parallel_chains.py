from langchain_ollama import ChatOllama
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
load_dotenv()

model1 = ChatOllama(
    model= "gemma2:2b",
    reasoning= False
)

model2 = ChatOllama(
    model="gemma4:e2b",
    reasoning=False
)

prompt1 = PromptTemplate(
    template = "Generate short and simple notes from the following \n {text}",
    input_variables = ['text']
)

prompt2 = PromptTemplate(
    template='Generate 5 short question and answers from the following text \n {text}',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='Merge the provided notes and quiz into a single document \n notes -> {notes} and {quiz}',
    input_variables=['notes', 'quiz']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel(
    notes=prompt1 | model1 | parser,
    quiz=prompt2 | model2 | parser,
)

chain = parallel_chain | prompt3 | model1 | parser

text = """
    What Is the KV Cache?
The KV cache stores the key and value vectors of every token a transformer has already processed, so each new token computes only its own query, key and value instead of recomputing the whole sequence. Causal attention means earlier keys and values never change during generation, which makes them safe to reuse. Caching cuts the attention work of each decode step from quadratic to linear in sequence length, at the cost of GPU memory that grows with context length and batch size. On TensorTonic you implement a decode step that appends to the KV cache and attends over it, then calculate how much memory the cache needs for MHA, MQA, GQA and MLA, with tests that check your output.

During autoregressive generation a transformer recomputes attention against the entire sequence at every step, and most of that work is redundant: the keys and values for tokens already processed are deterministic and do not change during the run. The KV cache is the optimization that exploits this redundancy. The rest of this chapter is about what is being cached, why caching it is mathematically safe, how much memory it costs, and the techniques that have grown up around it to keep that cost in check.

As you generate more text, GPU memory usage grows. For a single short request the model weights still dominate, but as context length and batch size grow, the KV cache can exceed the weight footprint and becomes the limiting factor in production serving workloads.

Long-context requests are also more expensive to serve in practice, which shows up indirectly in inference provider pricing. The KV cache is one of several reasons (memory bandwidth, scheduling, batching headroom all come into play), but it is the one that can comfortably scale context length where every prompt token has its keys and values cached, holding GPU memory for the entire duration of the request.

What You Will Learn
Why autoregressive decoding creates redundant computation
Exactly which vectors get cached and why they are safe to cache
How the cache is structured inside a real transformer (per-layer, per-head)
How to calculate KV cache memory for any model and context length
How LLMs Generate Text
Before we can understand what the KV cache solves, we need to understand how language models generate text. The process is called autoregressive decoding, and it works one token at a time.
"""
result = chain.invoke({'text': text})

print(result)