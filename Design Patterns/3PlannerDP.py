# type: ignore
"""A planner pattern that uses an LLM to turn a goal into ordered steps."""

from langchain_aws import ChatBedrockConverse


llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.2,
    max_tokens=400,
)


def create_plan(goal: str):
    """Ask the model for a concise, actionable plan."""
    goal = goal.strip()
    if not goal:
        return []

    result = llm.invoke(
        f"Create a practical numbered plan for this goal: {goal}. "
        "Include 4 to 6 concrete steps and no extra commentary."
    )
    return result.content


goal = input("Enter a goal: ").strip()
if not goal:
    goal = "Plan a weekend trip"

print(f"\nPlan for: {goal}\n{create_plan(goal)}")