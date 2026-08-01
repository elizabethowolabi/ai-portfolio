"""
agent.py
A small ReAct-style AI agent: it receives a user request, decides whether it
needs a tool, calls the tool if needed, and produces a final answer.

Design notes (worth mentioning in an interview):
- Uses a "routing" step where the LLM picks a tool name + tool input as
  strict JSON, which we parse and execute ourselves. This is more portable
  than relying on a specific provider's native function-calling format,
  and makes the reasoning step easy to log/debug.
- Falls back to a direct answer (no tool) when the LLM decides none is needed.

Requires: pip install -r requirements.txt
Requires env var: GEMINI_API_KEY  (free key: https://aistudio.google.com/apikey)
"""

import os
import json
from google import genai
from tools import TOOL_REGISTRY

MODEL = "gemini-flash-latest"

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))


def call_llm(prompt: str, temperature: float = 0.3) -> str:
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={"temperature": temperature},
    )
    return response.text.strip()


def build_router_prompt(user_message: str) -> str:
    tool_descriptions = "\n".join(
        f"- {name}: {meta['description']}" for name, meta in TOOL_REGISTRY.items()
    )
    return f"""You are a routing engine for an AI agent. You decide whether a user's
request needs one of the following tools, or can be answered directly.

Available tools:
{tool_descriptions}

Respond with ONLY valid JSON, no other text, in this exact shape:
{{"tool": "<tool_name or null>", "tool_input": "<string input for the tool, or null>", "reason": "<one short sentence>"}}

User request: "{user_message}"
"""


def route(user_message: str) -> dict:
    raw = call_llm(build_router_prompt(user_message), temperature=0)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        # Defensive fallback if the model wraps the JSON in extra text
        start, end = raw.find("{"), raw.rfind("}")
        return json.loads(raw[start:end + 1])


def final_answer(user_message: str, tool_name: str | None, tool_result: str | None) -> str:
    context = f"Tool used: {tool_name}\nTool result: {tool_result}" if tool_name else "No tool was needed."
    prompt = f"""User asked: "{user_message}"
{context}

Write a short, clear, helpful final answer for the user."""
    return call_llm(prompt, temperature=0.3)


def run_agent(user_message: str, verbose: bool = True) -> str:
    decision = route(user_message)
    tool_name = decision.get("tool")
    tool_input = decision.get("tool_input")

    if verbose:
        print(f"[router] decision: {decision}")

    tool_result = None
    if tool_name and tool_name in TOOL_REGISTRY:
        tool_result = TOOL_REGISTRY[tool_name]["function"](tool_input or "")
        if verbose:
            print(f"[tool:{tool_name}] result: {tool_result}")

    answer = final_answer(user_message, tool_name, tool_result)
    return answer


if __name__ == "__main__":
    print("Simple tool-using agent. Type 'quit' to exit.\n")
    while True:
        user_message = input("You: ")
        if user_message.strip().lower() in ("quit", "exit"):
            break
        answer = run_agent(user_message)
        print(f"\nAgent: {answer}\n")
