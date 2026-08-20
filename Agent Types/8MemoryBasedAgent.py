# type: ignore
"""A memory-based agent that uses remembered facts when answering."""

from langchain_aws import ChatBedrockConverse


llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.3,
    max_tokens=250,
)


def respond(message: str, memory: list[str]) -> str:
    words = message.strip().split(maxsplit=1)
    if words and words[0].lower() == "remember" and len(words) == 2:
        memory.append(words[1])
        return "I will remember that."
    if message.lower().strip() == "what do you remember?":
        return ", ".join(memory) if memory else "I do not remember anything yet."
    remembered_facts = "; ".join(memory) or "No facts have been remembered."
    result = llm.invoke(
        f"Answer the user using these remembered facts when relevant: {remembered_facts}\n"
        f"User message: {message}"
    )
    return result.content


memory = []
print("Type 'what do you remember?' or 'exit' to stop.")
while True:
    message = input("User: ")
    if message.lower().strip() == "exit":
        break
    print(f"Agent: {respond(message, memory)}")