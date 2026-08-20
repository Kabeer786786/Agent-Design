"""An observability pattern example: record what an agent step did."""

from time import perf_counter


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


ticket_id = input("Enter a ticket ID: ").strip() or "T-100"
status = observe_step("ticket lookup", lookup_status, ticket_id)
print(status)