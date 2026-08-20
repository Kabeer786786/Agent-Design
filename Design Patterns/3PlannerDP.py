"""A small planner that turns a goal into ordered, actionable steps."""


def create_plan(goal: str):
    """Return a simple plan for common goals."""
    goal = goal.strip()
    if not goal:
        return []

    if "trip" in goal.lower() or "travel" in goal.lower():
        return [
            "Choose the destination and travel dates",
            "Set a budget and book transport",
            "Book accommodation",
            "Prepare an itinerary and essentials checklist",
        ]

    return [
        f"Clarify the expected result of: {goal}",
        "Break the goal into smaller tasks",
        "Complete the tasks in dependency order",
        "Review the result against the original goal",
    ]


goal = input("Enter a goal: ").strip()
if not goal:
    goal = "Plan a weekend trip"

print(f"\nPlan for: {goal}")
for step_number, step in enumerate(create_plan(goal), start=1):
    print(f"{step_number}. {step}")