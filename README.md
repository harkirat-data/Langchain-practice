# Langchain-practice

Hands-on repository for practicing LangChain concepts, models, prompts, chains, runnables, and document loaders.

## Directory Structure

- `1.LLMs/` — Basic LLM notes and setup.
- `2.ChatModels/` — Chat model integrations (Hugging Face API).
- `3.EmbeddedModels/` — Embedding model examples.
- `Prompts/` — Prompt templates, JSON prompt generator, and Streamlit Research Tool UI.
- `chatbot/` — Interactive Ollama chatbot, message types, `ChatPromptTemplate`, and `MessagesPlaceholder`.
- `structured-output/` — `with_structured_output` using TypedDict, Pydantic, and JSON Schema.
- `output-parsers/` — `StrOutputParser`, `JsonOutputParser`, `StructuredOutputParser`, and `PydanticOutputParser`.
- `chains/` — Simple, sequential, parallel, and conditional LCEL chains.
- `runnables/` — `RunnableSequence`, `RunnableParallel`, `RunnablePassthrough`, `RunnableLambda`, and `RunnableBranch`.
- `document_loaders/` — `TextLoader` and `DirectoryLoader` examples with local summarization.

## Setup

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

## Running Examples

```powershell
# Streamlit UI (requires Ollama running locally)
.\venv\Scripts\streamlit.exe run Prompts\prompt_ui.py

# Chatbot / scripts
.\venv\Scripts\python.exe chatbot\chatbot.py
.\venv\Scripts\python.exe document_loaders\text_loader.py
.\venv\Scripts\python.exe document_loaders\directory_loader_demo.py
```
