"""A guardrailed agent that checks a request before producing a response."""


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
    return f"Request accepted. I will help with: {message}"


request = input("Enter a request: ")
print(answer(request))