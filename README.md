# Agent Design

This project is a small learning path for understanding agent types and reusable design patterns. Each numbered Python file is a standalone example. Read the function names first, then run the file and change the input.

## First-time setup

Use Python 3.10 or newer. From the project root, create and activate a virtual environment:

### Linux or macOS

```bash
python3 -m venv my_venv
source my_venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Windows PowerShell

```powershell
py -3 -m venv my_venv
.\my_venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The packages installed by `requirements.txt` are:

- `langchain`: agent and chain framework
- `langchain-aws`: AWS Bedrock integration
- `langchain-community`: SQLite-backed chat history
- `requests`: download web pages for the reflection example
- `beautifulsoup4`: extract article text from web pages
- `boto3`: AWS SDK used by the Bedrock integration

Python's standard library provides `sqlite3`, so no separate SQLite package is needed.

After activating the environment, verify the main imports:

```bash
python -c "from langchain.agents import create_agent; from langchain_aws import ChatBedrockConverse; print('Setup is ready')"
```

The model-backed examples use Amazon Bedrock with model ID `amazon.nova-lite-v1:0` in `us-east-1`. Before running them, configure AWS credentials and request access to that Bedrock model:

```bash
aws configure
```

The AWS identity needs permission to call Bedrock, including `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` where applicable. Do not put AWS access keys directly in the Python files. When finished, leave the virtual environment with `deactivate`.

## Agent Types

These examples move from predictable automation to agents that use models, tools, memory, and safety checks.

### Collection at a glance

| File | Agent type | Main idea | External setup |
| --- | --- | --- | --- |
| `Agent Types/1RuleBasedAgent.py` | Rule-based | Fixed conditions choose an action | None |
| `Agent Types/2LLMBasedAgent.py` | LLM-based | A model interprets input and explains a decision | LangChain + AWS Bedrock |
| `Agent Types/3HybridAgent.py` | Hybrid | Deterministic checks and model reasoning work together | LangChain + AWS Bedrock |
| `Agent Types/4LangchainAgent.py` | LangChain | A chain connects retrieval, prompting, and reflection | LangChain + AWS Bedrock |
| `Agent Types/5ReactiveAgent.py` | Reactive | Respond immediately from retrieved context | LangChain + AWS Bedrock |
| `Agent Types/6PlannerAgent.py` | Planner | Decompose a large request into steps | LangChain + AWS Bedrock |
| `Agent Types/7ToolBasedAgent.py` | Tool-based | Select and call a capability | LangChain + AWS Bedrock |
| `Agent Types/8MemoryBasedAgent.py` | Memory-based | Store facts during a conversation | LangChain + AWS Bedrock |
| `Agent Types/9GuardrailedAgent.py` | Guardrailed | Validate a request before answering | LangChain + AWS Bedrock |

### Detailed notes

- **Rule-based:** `1RuleBasedAgent.py` models a thermostat. It reads the temperature, applies rules, and chooses an action. It is fast and predictable, but only handles explicitly coded cases.
- **LLM-based:** `2LLMBasedAgent.py` asks an AWS Bedrock model to evaluate scholarship information. Natural-language interpretation is useful, but important decisions need careful checking.
- **Hybrid:** `3HybridAgent.py` combines fixed checks with an LLM. Rules handle simple or important constraints, while the model handles flexible explanations.
- **LangChain:** `4LangchainAgent.py` fetches web content, summarizes it, and asks the model to improve the summary. Each stage has one job and passes its output to the next stage.
- **Reactive:** `5ReactiveAgent.py` retrieves a topic from a small knowledge base, then asks the model to answer using that context. It responds to the current observation without building a long-term plan.
- **Planner:** `6PlannerAgent.py` asks an LLM to turn a broad task into an itinerary. Plans are useful for dependent steps, but should be checked as conditions change.
- **Tool-based:** `7ToolBasedAgent.py` chooses an `add` or `multiply` function from the request and calls it. Explicit, separate tools are easier to test and restrict.
- **Memory-based:** `8MemoryBasedAgent.py` stores facts in a list for the current process. Real applications need persistence, privacy rules, and memory cleanup.
- **Guardrailed:** `9GuardrailedAgent.py` validates a request before the agent responds. It can reject empty, oversized, or otherwise disallowed input before a sensitive operation.

## Design Patterns

These examples show reusable ways to organize agent behavior. Each file isolates one idea so the input, decision, and output remain visible.

### Pattern map

| File | Pattern | One-sentence explanation | External setup |
| --- | --- | --- | --- |
| `Design Patterns/1ReflectionDP.py` | Reflection | Generate an answer, review it, and improve it | LangChain + AWS Bedrock |
| `Design Patterns/2ReactDP.py` | ReAct | Reason about what to do, act, and observe the result | None |
| `Design Patterns/3PlannerDP.py` | Planner | Turn a goal into ordered steps | LangChain + AWS Bedrock |
| `Design Patterns/4MemoryDP.py` | Memory | Keep conversation history across turns | LangChain + SQLite |
| `Design Patterns/5ToolDP.py` | Tool | Select a named capability and execute it | LangChain + AWS Bedrock |
| `Design Patterns/6GuardrailDP.py` | Guardrail | Validate input before processing it | LangChain + AWS Bedrock |
| `Design Patterns/7ObservabilityDP.py` | Observability | Record success, failure, and duration | LangChain + AWS Bedrock |

### Detailed notes

- **Reflection:** `1ReflectionDP.py` creates a summary, reviews it through a second prompt, and improves it. This helps with writing and quality control, at the cost of extra latency and model calls.
- **ReAct:** `2ReactDP.py` makes the `think -> act -> observe` cycle visible. In a larger agent, the action could be a search, API call, or database query.
- **Planner:** `3PlannerDP.py` turns a broad goal into a numbered plan. Planning separates deciding what should happen from carrying out each step.
- **Memory:** `4MemoryDP.py` uses LangChain message history backed by SQLite. Memory improves continuity, but requires decisions about storage, retention, privacy, and cleanup.
- **Tool:** `5ToolDP.py` keeps capabilities in a `TOOLS` registry. Production tools should validate permissions, arguments, and side effects.
- **Guardrail:** `6GuardrailDP.py` checks for empty, oversized, or blocked input. Input checks are useful, but are only one layer of a security system.
- **Observability:** `7ObservabilityDP.py` records whether a step succeeded, failed, and how long it took. These signals become logs, metrics, and traces in a real service.

### How the patterns fit together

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

Run commands from the project root:

```bash
python "Agent Types/1RuleBasedAgent.py"
python "Design Patterns/2ReactDP.py"
```

The model-backed examples use LangChain and AWS Bedrock:

```bash
python "Agent Types/2LLMBasedAgent.py"
python "Agent Types/3HybridAgent.py"
python "Agent Types/4LangchainAgent.py"
python "Agent Types/5ReactiveAgent.py"
python "Agent Types/6PlannerAgent.py"
python "Agent Types/7ToolBasedAgent.py"
python "Agent Types/8MemoryBasedAgent.py"
python "Agent Types/9GuardrailedAgent.py"
python "Design Patterns/1ReflectionDP.py"
python "Design Patterns/4MemoryDP.py"
python "Design Patterns/3PlannerDP.py"
python "Design Patterns/5ToolDP.py"
python "Design Patterns/6GuardrailDP.py"
python "Design Patterns/7ObservabilityDP.py"
```

Install the packages used by those files and configure AWS credentials and Bedrock model access before running them. These scripts are teaching examples, not production-ready security or decision systems.

## Suggested learning order

Start with `Agent Types/1RuleBasedAgent.py`, then compare the tool-based and guardrailed agent examples. Study `Design Patterns/2ReactDP.py`, `Design Patterns/3PlannerDP.py`, and `Design Patterns/5ToolDP.py` to learn the core control flow. Next add memory, observability, and reactive context, then finish with the model-backed and LangChain examples. Reflection is useful after the basic flow is clear.