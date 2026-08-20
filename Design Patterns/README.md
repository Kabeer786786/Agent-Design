# Design Patterns

These examples show reusable ways to organize agent behavior. They are deliberately small: each file isolates one idea so you can see the input, the decision, and the output without a large framework hiding the flow.

## Pattern map

| File | Pattern | One-sentence explanation | External setup |
| --- | --- | --- | --- |
| `1ReflectionDP.py` | Reflection | Generate an answer, review it, and improve it | LangChain + AWS Bedrock |
| `2ReactDP.py` | ReAct | Reason about what to do, act, observe the result | None |
| `3PlannerDP.py` | Planner | Turn a goal into ordered steps | None |
| `4MemoryDP.py` | Memory | Keep conversation history across turns | LangChain + SQLite |
| `5ToolDP.py` | Tool | Select a named capability and execute it | None |
| `6GuardrailDP.py` | Guardrail | Validate input before processing it | None |
| `7ObservabilityDP.py` | Observability | Record success, failure, and duration | None |

## Detailed notes

### 1. Reflection pattern

`1ReflectionDP.py` creates a summary, then sends that summary through a second prompt asking for improvements. Reflection is useful for writing, evaluation, and quality control. It adds a review stage, but it also adds latency and cost, so use it where the improvement is worth the extra model call.

### 2. ReAct pattern

`2ReactDP.py` makes the cycle visible as `think -> act -> observe`. For each number, the script decides whether it is even, adds it when appropriate, and prints the current result. In a larger agent, the action could be a search, API call, or database query.

### 3. Planner pattern

`3PlannerDP.py` turns a broad goal into a numbered plan. Planning separates deciding what should happen from carrying out each step. Plans are helpful for multi-step work, but an agent should re-check assumptions when a step fails or new information appears.

### 4. Memory pattern

`4MemoryDP.py` uses LangChain message history backed by SQLite. The conversation can refer to earlier turns because the history is loaded for the same session. Memory improves continuity, but it introduces important questions about storage, retention, privacy, and which details should be remembered.

### 5. Tool pattern

`5ToolDP.py` keeps capabilities in a `TOOLS` registry. The caller chooses a known tool and passes it typed inputs. This pattern makes actions explicit and testable; production tools should also validate permissions, arguments, and side effects.

### 6. Guardrail pattern

`6GuardrailDP.py` checks for empty, oversized, or blocked input before accepting it. Guardrails should sit close to the boundary they protect. Input checks are useful, but they are only one layer and should not be treated as a complete security system.

### 7. Observability pattern

`7ObservabilityDP.py` wraps a step and records whether it succeeded, failed, and how long it took. These small signals become logs, metrics, and traces in a real service. Without observability, a multi-step agent can fail silently and become difficult to debug.

## How the patterns fit together

A robust agent often combines several patterns:

1. A **planner** creates the next steps.
2. **Guardrails** validate the request and planned actions.
3. The agent uses **ReAct** to choose an action.
4. A **tool** performs the action.
5. **Memory** supplies relevant earlier context.
6. **Observability** records the run.
7. **Reflection** reviews the final result when quality matters.

No single pattern solves every problem. The right design depends on how much autonomy, context, reliability, and traceability the application needs.

## How to run

From the project root:

```bash
python "Design Patterns/2ReactDP.py"
python "Design Patterns/3PlannerDP.py"
python "Design Patterns/5ToolDP.py"
python "Design Patterns/6GuardrailDP.py"
python "Design Patterns/7ObservabilityDP.py"
```

The model-backed examples require LangChain, AWS credentials, and access to the configured Bedrock model:

```bash
python "Design Patterns/1ReflectionDP.py"
python "Design Patterns/4MemoryDP.py"
```

## Recommended study order

Run `2ReactDP.py`, `3PlannerDP.py`, and `5ToolDP.py` first to learn the control flow. Then add `6GuardrailDP.py` and `7ObservabilityDP.py` to see how safety and debugging wrap that flow. Finish with reflection and memory, which demonstrate model quality and state across turns.