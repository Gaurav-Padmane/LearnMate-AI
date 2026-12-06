
from src.agents.calculator_agent import ask_calculator_agent

question = "Add 125 and 8 using the calculator tool."

response = ask_calculator_agent(question)

print("\nUser Question:")
print(question)

print("\nAgent Response:")
print(response)
