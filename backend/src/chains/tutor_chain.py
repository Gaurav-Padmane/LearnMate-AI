from src.llm.nvidia_llm import llm
from src.prompts.tutor_prompt import tutor_prompt
from langchain_core.output_parsers import StrOutputParser

tutor_chain = tutor_prompt | llm | StrOutputParser()

