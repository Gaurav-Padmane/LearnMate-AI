
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

chat_history_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are LearnMate AI, a helpful study assistant."
    ),
    MessagesPlaceholder(variable_name="chat_history"),
    (
        "human",
        "{question}"
    )
])
