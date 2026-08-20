# type: ignore
"""A tool pattern using create_agent to select a small, safe calculator tool."""

from langchain.agents import create_agent
from langchain_aws import ChatBedrockConverse
from langchain_core.tools import tool


@tool
def add_numbers(first: float, second: float) -> float:
    """Add two numbers."""
    return first + second


@tool
def multiply_numbers(first: float, second: float) -> float:
    """Multiply two numbers."""
    return first * second


llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0,
    max_tokens=250,
)

agent = create_agent(
    model=llm,
    tools=[add_numbers, multiply_numbers],
    system_prompt="Choose the correct calculator tool and use it for arithmetic requests.",
)


request = input("Ask to add or multiply two numbers: ").strip() or "Add 4 and 6"
response = agent.invoke({"messages": [{"role": "user", "content": request}]})
print(response["messages"][-1].content)