from langchain_core.output_parsers import JsonOutputParser

parser = JsonOutputParser()

response = """
{
    "name": "LearnMate AI",
    "language": "Python",
    "purpose": "AI Study Assistant"
}
"""

result = parser.parse(response)

print(result)
print(type(result))
print(result["name"])