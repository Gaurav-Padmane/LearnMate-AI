
from src.llm.nvidia_llm import llm
from src.prompts.chat_history_prompt import chat_history_prompt

from langchain_core.output_parsers import StrOutputParser

history_chain = chat_history_prompt | llm | StrOutputParser()
