# type: ignore
"""A guardrailed agent that validates input before asking an LLM to respond."""

from langchain_aws import ChatBedrockConverse


llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.2,
    max_tokens=250,
)


def check_request(request: str) -> tuple[bool, str]:
    cleaned_request = request.strip()
    if not cleaned_request:
        return False, "Please enter a request."
    if len(cleaned_request) > 100:
        return False, "Please keep the request under 100 characters."
    return True, cleaned_request


def answer(request: str) -> str:
    is_allowed, message = check_request(request)
    if not is_allowed:
        return f"Request blocked: {message}"
    result = llm.invoke(
        f"Answer this user request briefly and helpfully: {message}"
    )
    return f"Request accepted. {result.content}"


request = input("Enter a request: ")
print(answer(request))