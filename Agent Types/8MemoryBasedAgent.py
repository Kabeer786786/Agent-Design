"""A memory-based agent that remembers facts during one conversation."""


def respond(message: str, memory: list[str]) -> str:
    words = message.strip().split(maxsplit=1)
    if words and words[0].lower() == "remember" and len(words) == 2:
        memory.append(words[1])
        return "I will remember that."
    if message.lower().strip() == "what do you remember?":
        return ", ".join(memory) if memory else "I do not remember anything yet."
    return "I can remember facts. Try: remember my favorite color is blue"


memory = []
print("Type 'what do you remember?' or 'exit' to stop.")
while True:
    message = input("User: ")
    if message.lower().strip() == "exit":
        break
    print(f"Agent: {respond(message, memory)}")