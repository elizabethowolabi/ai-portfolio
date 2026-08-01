# Tool-Using AI Agent

A small ReAct-style agent that decides whether a user request needs a tool
(calculator, date/time lookup, word counter, BMI calculator), calls it, and
produces a final natural-language answer.

## Why this design

Instead of relying on one provider's native "function calling" JSON schema,
the router step just asks the LLM to output a small JSON object
(`{"tool": ..., "tool_input": ..., "reason": ...}`). This is:

- Easy to log and debug — you can see exactly what the model decided and why.
- Portable — the same pattern works with any LLM API, not just ones that
  support a specific function-calling format.
- A good demonstration of understanding _how_ agent frameworks work under
  the hood, rather than only knowing how to call a library.

## Setup

```bash
pip install -r requirements.txt
set GEMINI_API_KEY=your-free-key-here      (Windows Command Prompt)   # https://aistudio.google.com/apikey (no card needed)
python agent.py
```

## Example run

```
You: What's 45 * (12 + 3)?
[router] decision: {'tool': 'calculator', 'tool_input': '45 * (12 + 3)', 'reason': 'Arithmetic expression'}
[tool:calculator] result: 45 * (12 + 3) = 675

Agent: 45 * (12 + 3) equals 675.
```

![Example output](example-run1.png)
![Example output](example-run2.png)

## Adding a new tool

Add one entry to `TOOL_REGISTRY` in `tools.py` with a `function` and a
`description`. The router automatically becomes aware of it — no changes
needed in `agent.py`.

## What I'd improve with more time

- Add retries/validation if the router returns malformed JSON.
- Support multi-step tool chains (currently one tool call per request).
- Add real function-calling (Gemini's native tool-calling) as an alternative backend
  and compare reliability against the JSON-routing approach.
- Add unit tests for each tool (see project 04 in this portfolio for the
  testing-harness approach applied to prompts/agents).
