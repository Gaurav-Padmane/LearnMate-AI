
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from src.llm.nvidia_llm import llm
from src.parsers.quiz_schema import QuizResponse


# Step 1: Initialize the parser
parser = PydanticOutputParser(
    pydantic_object=QuizResponse
)


# Step 2: Create the prompt
prompt = ChatPromptTemplate.from_template("""
You are LearnMate AI, an expert quiz generator.

Generate exactly 5 MCQs about: {topic}

Follow this JSON structure:

{format_instructions}

STRICT RULES:

1. Generate exactly 5 questions.
2. Every question MUST contain all four fields:
   - question
   - options
   - correct_answer
   - explanation

3. Options MUST contain exactly A, B, C and D.
4. correct_answer MUST be A, B, C or D.
5. Every field must contain a complete value.
6. Never leave fields empty or missing.
7. Keep questions and explanations concise.
8. Return the complete JSON object.
9. Do not stop before all five questions are complete.
""").partial(
    format_instructions=parser.get_format_instructions()
)


# Debug chain: inspect raw LLM response
debug_chain = prompt | llm

# Keep your original Pydantic chain separately
pydantic_quiz_chain = (
    prompt | llm | parser
).with_retry(
    stop_after_attempt=3
)