from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, TextLoader

loader = DirectoryLoader(
    path=str(Path(__file__).parent),
    glob="*.txt",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"},
)

for doc in loader.lazy_load():
    print("Source:", doc.metadata)
    print(doc.page_content)
