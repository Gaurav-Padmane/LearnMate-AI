
from src.llm.nvidia_llm import llm
from src.prompts.chat_prompt import chat_prompt

from langchain_core.output_parsers import StrOutputParser

chat_chain = chat_prompt | llm | StrOutputParser()
