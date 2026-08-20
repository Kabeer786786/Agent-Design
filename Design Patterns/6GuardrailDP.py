# type: ignore
"""A guardrail pattern that validates input before calling an LLM."""

from langchain_aws import ChatBedrockConverse


llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.2,
    max_tokens=250,
)


def validate_request(request: str) -> tuple[bool, str]:
    request = request.strip()
    if not request:
        return False, "Request cannot be empty."
    if len(request) > 120:
        return False, "Request must be 120 characters or fewer."
    blocked_words = {"password", "secret", "malware"}
    if any(word in request.lower().split() for word in blocked_words):
        return False, "Request contains a blocked word."
    return True, request


request = input("Enter a request: ")
is_valid, message = validate_request(request)
if is_valid:
    result = llm.invoke(
        f"Answer this request clearly and briefly: {message}"
    )
    print(f"Accepted request: {result.content}")
else:
    print(f"Rejected request: {message}")