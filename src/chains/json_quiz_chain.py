from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

from src.llm.nvidia_llm import llm

parser = JsonOutputParser()

prompt = ChatPromptTemplate.from_template("""
You are LearnMate AI.

Generate 5 MCQs about: {topic}

Return the result in this JSON format:

{format_instructions}

Make sure every question has:
- A question
- Four options: A, B, C, D
- One correct answer
- An explanation
""").partial(
    format_instructions=parser.get_format_instructions()
)

json_quiz_chain = prompt | llm | parser