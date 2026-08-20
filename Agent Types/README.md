# Agent Types

This folder is a small learning path from predictable automation to agents that use models, tools, memory, and safety checks. Each numbered file is a standalone example. Read the function names first, then run the file and change the input.

## The collection at a glance

| File | Agent type | Main idea | External setup |
| --- | --- | --- | --- |
| `1RuleBasedAgent.py` | Rule-based | Fixed conditions choose an action | None |
| `2LLMBasedAgent.py` | LLM-based | A model interprets input and explains a decision | LangChain + AWS Bedrock |
| `3HybridAgent.py` | Hybrid | Deterministic checks and model reasoning work together | LangChain + AWS Bedrock |
| `4LangchainAgent.py` | LangChain | A chain connects retrieval, prompting, and reflection | LangChain + AWS Bedrock |
| `5ReactiveAgent.py` | Reactive | Respond immediately from retrieved context | LangChain + AWS Bedrock |
| `6PlannerAgent.py` | Planner | Decompose a large request into steps | LangChain + AWS Bedrock |
| `7ToolBasedAgent.py` | Tool-based | Select and call a capability | None |
| `8MemoryBasedAgent.py` | Memory-based | Store facts during a conversation | None |
| `9GuardrailedAgent.py` | Guardrailed | Validate a request before answering | None |

## Detailed notes

### 1. Rule-based agent

`1RuleBasedAgent.py` models a thermostat. It is the clearest example of an agent loop: read the temperature, apply rules, and choose an action. It is fast and predictable, but it can only handle cases that were explicitly coded.

### 2. LLM-based agent

`2LLMBasedAgent.py` asks an AWS Bedrock model to evaluate scholarship information. The model is useful when the input is written in natural language, but the result should be checked carefully when the decision matters.

### 3. Hybrid agent

`3HybridAgent.py` combines fixed checks with an LLM. Rules handle simple or important constraints, while the model handles flexible explanations. This is often a practical production shape because it balances control and language flexibility.

### 4. LangChain agent

`4LangchainAgent.py` shows a LangChain pipeline that fetches web content, summarizes it, and asks the model to improve the summary. The important idea is composition: each stage has one job and passes its output to the next stage.

### 5. Reactive agent

`5ReactiveAgent.py` looks up a topic in a small knowledge base, then asks the model to answer using that context. Reactive agents respond to the current observation and do not build a long-term plan.

### 6. Planner agent

`6PlannerAgent.py` asks an LLM to turn a broad task into an itinerary. Planning is useful when a task has multiple dependent steps, but plans should be checked as conditions change.

### 7. Tool-based agent

`7ToolBasedAgent.py` chooses an `add` or `multiply` function from the request and calls it. A tool-based agent extends what it can do through explicit capabilities. Keeping tools separate makes them easier to test and restrict.

### 8. Memory-based agent

`8MemoryBasedAgent.py` stores facts in a list for the current process. It demonstrates the basic memory lifecycle: write a fact, retrieve the stored facts, and use them in a later response. Real applications need persistence, privacy rules, and memory cleanup.

### 9. Guardrailed agent

`9GuardrailedAgent.py` validates the request before the agent responds. Guardrails are a boundary around the model or action layer; they can reject empty, oversized, or otherwise disallowed input before it reaches a sensitive operation.

## How to run

From the project root:

```bash
python "Agent Types/1RuleBasedAgent.py"
python "Agent Types/7ToolBasedAgent.py"
python "Agent Types/8MemoryBasedAgent.py"
python "Agent Types/9GuardrailedAgent.py"
```

The remaining examples use LangChain and AWS Bedrock:

```bash
python "Agent Types/2LLMBasedAgent.py"
python "Agent Types/3HybridAgent.py"
python "Agent Types/4LangchainAgent.py"
python "Agent Types/5ReactiveAgent.py"
python "Agent Types/6PlannerAgent.py"
```

Install the packages used by those files and configure AWS credentials and Bedrock model access before running them. These scripts are teaching examples, not production-ready security or decision systems.

## Suggested learning order

Start with `1RuleBasedAgent.py`, then compare `7ToolBasedAgent.py` and `9GuardrailedAgent.py`. Next study `5ReactiveAgent.py` and `6PlannerAgent.py` to see how context and task decomposition change the control flow. Finish with the LLM and LangChain examples, where the model becomes one part of a larger system.
