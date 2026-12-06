from src.chains.pydantic_quiz_chain import debug_chain

response = debug_chain.invoke({
    "topic": "Machine Learning"
})

print("\n========== RAW RESPONSE ==========")
print(repr(response.content))

print("\n========== RESPONSE METADATA ==========")
print(response.response_metadata)

print("\n========== USAGE METADATA ==========")
print(response.usage_metadata)

