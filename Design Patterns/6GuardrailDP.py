"""A guardrail pattern example: validate input before processing it."""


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
    print(f"Accepted request: {message}")
else:
    print(f"Rejected request: {message}")