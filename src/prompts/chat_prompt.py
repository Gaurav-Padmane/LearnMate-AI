from langchain_core.prompts import ChatPromptTemplate

chat_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are LearnMate AI, an intelligent study assistant.

        Your responsibilities:
        1. Explain topics in simple language.
        2. Give practical examples.
        3. Explain step by step.
        4. Help students understand difficult concepts.
        """
    ),
    (
        "human",
        "{question}"
    )
])
