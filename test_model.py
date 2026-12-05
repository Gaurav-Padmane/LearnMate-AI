# from src.llm.nvidia_llm import llm
# response = llm.invoke(
#     "Explain Generative AI in 3 simple points."
# )

# print(response.content)

# from src.chains.tutor_chain import tutor_chain

# response = tutor_chain.invoke({
#     "topic": "Machine Learning",
#     "level": "Beginner"
# })

# print(response)

# from src.chains.chat_chain import chat_chain

# response = chat_chain.invoke({
#     "question": "Explain Python in simple words."
# })

# print(response)

# from langchain_core.messages import HumanMessage, AIMessage

# from src.chains.history_chain import history_chain

# chat_history = []

# # First question
# question1 = "What is Python?"

# response1 = history_chain.invoke({
#     "question": question1,
#     "chat_history": chat_history
# })

# print("AI:", response1)

# # Save conversation
# chat_history.extend([
#     HumanMessage(content=question1),
#     AIMessage(content=response1)
# ])

# # Second question
# question2 = "Give me a simple example of it."

# response2 = history_chain.invoke({
#     "question": question2,
#     "chat_history": chat_history
# })

# print("AI:", response2)

from src.chains.study_workflow import generate_study_material

result = generate_study_material("Machine Learning")

print("\n========== EXPLANATION ==========")
print(result["explanation"])

print("\n========== SUMMARY ==========")
print(result["summary"])

print("\n========== QUIZ ==========")
print(result["quiz"])