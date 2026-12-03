from pathlib import Path
from langchain_core.prompts import PromptTemplate

# template
template = PromptTemplate(
    template="""
    Please summarize the research paper titled "{paper_input}" with the following specifications:
    Explanation Style: {style_input}
    Explanation Length: {length_input}
""",
    input_variables=['paper_input', 'style_input', 'length_input'],
)

template.save(Path(__file__).with_name("template.json"))
