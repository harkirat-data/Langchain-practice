# Document Loaders

Examples demonstrating LangChain document loaders using `langchain_community.document_loaders`:

- `text_loader.py` — Loads `document.txt` with `TextLoader` and summarizes it using a local Ollama `gemma2:2b` LCEL chain (`prompt | model | parser`).
- `directory_loader_demo.py` — Loads `.txt` files from this directory lazily using `DirectoryLoader` and `lazy_load()`.
- `document.txt` — Sample poem text used by the loader scripts.

## Run

```powershell
.\venv\Scripts\python.exe document_loaders\text_loader.py
.\venv\Scripts\python.exe document_loaders\directory_loader_demo.py
```
