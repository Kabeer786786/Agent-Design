# type: ignore
"""An observability pattern example: record what an agent step did."""

from langchain_aws import ChatBedrockConverse
from time import perf_counter


llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.2,
    max_tokens=250,
)


def observe_step(step_name, function, *args, **kwargs):
    start_time = perf_counter()
    try:
        result = function(*args, **kwargs)
        duration = perf_counter() - start_time
        print(f"[OK] {step_name} completed in {duration:.4f}s")
        return result
    except Exception as error:
        duration = perf_counter() - start_time
        print(f"[ERROR] {step_name} failed in {duration:.4f}s: {error}")
        raise


def lookup_status(ticket_id: str) -> str:
    if not ticket_id.strip():
        raise ValueError("ticket ID is required")
    return f"Ticket {ticket_id} is being reviewed"


def summarize_status(status: str) -> str:
    result = llm.invoke(
        f"Summarize this support ticket status in one concise sentence: {status}"
    )
    return result.content


ticket_id = input("Enter a ticket ID: ").strip() or "T-100"
status = observe_step("ticket lookup", lookup_status, ticket_id)
summary = observe_step("status summary", summarize_status, status)
print(summary)