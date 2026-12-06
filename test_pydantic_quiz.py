from src.chains.pydantic_quiz_chain import pydantic_quiz_chain

result = pydantic_quiz_chain.invoke({"topic": "Machine Learning"})

print("\nGenerated Quiz:")
print(result)

print("\nData Type:")
print(type(result))

print("\nFirst Question:")
print(result.questions[0].question)

print("\nCorrect Answer:")
print(result.questions[0].correct_answer)


# Additional validation checks
assert len(result.questions) == 5

for question in result.questions:
    assert set(question.options.keys()) == {"A", "B", "C", "D"}
    assert question.correct_answer in {"A", "B", "C", "D"}
    assert question.question.strip()
    assert question.explanation.strip()

print("\nAll validation checks passed!")