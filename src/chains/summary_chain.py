from src.llm.nvidia_llm import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

summary_prompt = ChatPromptTemplate.from_template("""
Summarize the following study material.

Content:
{content}

Instructions:
1. Use bullet points.
2. Include the most important concepts.
3. Keep the summary concise.
""")

summary_chain = (
    summary_prompt
    | llm
    | StrOutputParser()
)