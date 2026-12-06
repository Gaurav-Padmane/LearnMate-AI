from src.llm.nvidia_llm import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

quiz_prompt = ChatPromptTemplate.from_template("""
Create 5 multiple-choice questions based on this study material.

Content:
{content}

For each question:
- Provide 4 options (A, B, C, D).
- Clearly identify the correct answer.
- Add a one-line explanation.
""")

quiz_chain = (
    quiz_prompt
    | llm
    | StrOutputParser()
)