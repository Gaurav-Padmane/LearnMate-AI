from src.llm.nvidia_llm import llm
response = llm.invoke(
    "Explain Generative AI in 3 simple points."
)

print(response.content)