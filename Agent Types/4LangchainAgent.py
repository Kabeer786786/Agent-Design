# type: ignore
"""A basic LangChain agent that chooses and calls calculator tools."""

from langchain.agents import create_agent
from langchain_aws import ChatBedrockConverse
from langchain_core.tools import tool


@tool
def add(first: float, second: float) -> float:
	"""Add two numbers."""
	return first + second


@tool
def multiply(first: float, second: float) -> float:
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
	tools=[add, multiply],
	system_prompt="You are a calculator agent. Use the available tools for arithmetic and state the result clearly.",
)

request = input("Ask me to add or multiply two numbers: ").strip()
if not request:
	request = "Add 4 and 6"

response = agent.invoke({"messages": [{"role": "user", "content": request}]})
print(response["messages"][-1].content)