"""A tool-based agent that selects a calculator tool from a user request."""


def add(first: float, second: float) -> float:
    return first + second


def multiply(first: float, second: float) -> float:
    return first * second


def choose_tool(request: str):
    if "multiply" in request.lower() or "product" in request.lower():
        return multiply, "multiply"
    return add, "add"


request = input("Ask to add or multiply two numbers: ").strip()
tool, tool_name = choose_tool(request)
first = float(input("First number: "))
second = float(input("Second number: "))
print(f"Tool selected: {tool_name}")
print(f"Answer: {tool(first, second)}")