# type: ignore
from langchain_aws import ChatBedrockConverse
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.5,
    max_tokens=500,
)

prompt_template = """
You are a task planner. Break down the task into smaller, actionable steps and output each step in a clear and concise manner.

Task: {task}

Output a step by step itinery with time and places
Steps:
"""

planner_prompt = ChatPromptTemplate.from_template(prompt_template)

planner_agent = planner_prompt | llm | StrOutputParser()

task = input("Enter the task: ")

response = planner_agent.invoke({"task":task})

print(response)