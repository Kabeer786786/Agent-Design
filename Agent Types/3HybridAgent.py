# type: ignore
"""A hybrid agent that combines fixed eligibility rules with an LLM explanation."""

from langchain_aws import ChatBedrockConverse


def check_eligibility(age: int, marks: int, has_extra_curricular: bool) -> bool:
	"""Apply the deterministic part of the scholarship decision."""
	return age >= 20 and marks >= 85 and has_extra_curricular


def explain_decision(age: int, marks: int, has_extra_curricular: bool, eligible: bool) -> str:
	"""Ask the model to explain a decision that was already made by the rules."""
	llm = ChatBedrockConverse(
		model_id="amazon.nova-lite-v1:0",
		region_name="us-east-1",
		temperature=0.2,
		max_tokens=250,
	)
	result = llm.invoke(
		f"""
		Explain this scholarship decision in two concise sentences.
		The deterministic result is {"Eligible" if eligible else "Not Eligible"}.
		Student age: {age}
		Marks: {marks}
		Participates in extracurricular activities: {has_extra_curricular}
		Do not change the result.
		"""
	)
	return result.content


age = int(input("Enter the student's age: "))
marks = int(input("Enter the student's marks: "))
extra_curricular = input("Participates in extracurricular activities? (yes/no): ").strip().lower()
has_extra_curricular = extra_curricular in {"yes", "y"}

eligible = check_eligibility(age, marks, has_extra_curricular)
print(f"Rule-based result: {'Eligible' if eligible else 'Not Eligible'}")
print("LLM explanation:")
print(explain_decision(age, marks, has_extra_curricular, eligible))
