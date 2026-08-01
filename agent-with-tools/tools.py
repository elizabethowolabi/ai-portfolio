"""
tools.py
Defines the tools (functions) available to the agent.
Each tool has a name, a description (used in the prompt so the LLM knows
when to use it), and a callable that executes it.
"""

import math
import datetime


def calculator(expression: str) -> str:
    """Safely evaluate a basic arithmetic expression, e.g. '12 * (3 + 4)'."""
    allowed = "0123456789+-*/(). "
    if not all(ch in allowed for ch in expression):
        return "Error: expression contains characters that are not allowed."
    try:
        # eval is limited to arithmetic only via the character whitelist above
        result = eval(expression, {"__builtins__": {}}, {})
        return f"{expression} = {result}"
    except Exception as e:
        return f"Error evaluating expression: {e}"


def get_current_datetime(_: str = "") -> str:
    """Return the current date and time."""
    return datetime.datetime.now().strftime("Current date/time: %Y-%m-%d %H:%M:%S")


def word_counter(text: str) -> str:
    """Count words and characters in a piece of text."""
    words = len(text.split())
    chars = len(text)
    return f"Word count: {words}, Character count: {chars}"


def bmi_helper(query: str) -> str:
    """
    Very small health-utility tool (fits a FemTech/health-adjacent portfolio):
    expects input like 'weight_kg=60,height_m=1.65'
    """
    try:
        parts = dict(p.split("=") for p in query.split(","))
        weight = float(parts["weight_kg"])
        height = float(parts["height_m"])
        bmi = weight / (height ** 2)
        return f"BMI = {round(bmi, 2)}"
    except Exception:
        return ("Error: expected format 'weight_kg=60,height_m=1.65'")


# Registry the agent will read from. Adding a new tool = add one entry here.
TOOL_REGISTRY = {
    "calculator": {
        "function": calculator,
        "description": "Evaluate a basic arithmetic expression. Input: a math expression string."
    },
    "get_current_datetime": {
        "function": get_current_datetime,
        "description": "Get the current date and time. Input: ignored."
    },
    "word_counter": {
        "function": word_counter,
        "description": "Count words/characters in a block of text. Input: the text."
    },
    "bmi_helper": {
        "function": bmi_helper,
        "description": "Compute BMI. Input format: 'weight_kg=60,height_m=1.65'."
    },
}
