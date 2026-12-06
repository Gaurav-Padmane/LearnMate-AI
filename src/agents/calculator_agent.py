
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from src.llm.nvidia_llm import llm
from src.tools.calculator import calculator


# 1. Register tools with the LLM
tools = [calculator]

# 2. Bind tools to the NVIDIA LLM
llm_with_tools = llm.bind_tools(tools)

# 3. Create a tool lookup
tool_map = {
    tool.name: tool
    for tool in tools
}


def ask_calculator_agent(user_question: str):

    messages = [
        SystemMessage(
            content="You are a helpful assistant. Use the calculator tool whenever arithmetic is required."
        ),
        HumanMessage(content=user_question)
    ]

    # 4. Ask the LLM
    ai_message = llm_with_tools.invoke(messages)

    # 5. Check whether the LLM requested a tool
    if not ai_message.tool_calls:
        return ai_message.content

    messages.append(ai_message)

    # 6. Execute requested tools
    for tool_call in ai_message.tool_calls:

        selected_tool = tool_map[tool_call["name"]]

        tool_result = selected_tool.invoke(tool_call["args"])

        messages.append(
            ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_call["id"]
            )
        )

    # 7. Ask LLM to generate the final response
    final_response = llm_with_tools.invoke(messages)

    return final_response.content
