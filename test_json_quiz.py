from src.chains.json_quiz_chain import json_quiz_chain

result = json_quiz_chain.invoke({
    "topic": "Machine Learning"
})

print(result)

print("\nData type:", type(result))

print("\nFirst question:")
print(result["questions"][0]["question"])