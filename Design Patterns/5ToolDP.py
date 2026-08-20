"""A tool pattern example: choose a small, safe tool for a user request."""


def add_numbers(first: float, second: float) -> float:
    return first + second


def multiply_numbers(first: float, second: float) -> float:
    return first * second


TOOLS = {
    "add": add_numbers,
    "multiply": multiply_numbers,
}


def run_tool(tool_name: str, first: float, second: float) -> float:
    tool = TOOLS.get(tool_name)
    if tool is None:
        raise ValueError(f"Unknown tool: {tool_name}")
    return tool(first, second)


tool_name = input("Choose a tool (add/multiply): ").strip().lower() or "add"
first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))
print(f"Result: {run_tool(tool_name, first, second)}")