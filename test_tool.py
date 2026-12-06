
from src.tools.calculator import calculator

result = calculator.invoke({
    "a": 10,
    "b": 20
})

print("Result:", result)
print("Tool Name:", calculator.name)
print("Tool Description:", calculator.description)
