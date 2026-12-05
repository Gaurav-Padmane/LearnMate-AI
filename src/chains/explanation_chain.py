from src.llm.nvidia_llm import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

explanation_prompt = ChatPromptTemplate.from_template("""
You are LearnMate AI, an expert tutor.

Explain the following topic: {topic}

Instructions:
1. Use simple language.
2. Explain concepts step by step.
3. Include practical examples.
4. Highlight important points.
""")

explanation_chain = (
    explanation_prompt
    | llm
    | StrOutputParser()
)