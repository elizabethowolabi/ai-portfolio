"""
chatbot.py
A small conversational FemTech FAQ assistant, used to demonstrate prompt
engineering and conversation-flow design.

Run with --version v1 (baseline) or --version v2 (refined) to compare outputs
for the same questions. See PROMPT_EVALUATION.md for the documented findings.

Requires env var: GEMINI_API_KEY (free key: https://aistudio.google.com/apikey)
"""

import os
import argparse
from google import genai

MODEL = "gemini-flash-latest"
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))


def load_system_prompt(version: str) -> str:
    path = os.path.join("prompts", f"{version}_system_prompt.txt")
    with open(path, "r") as f:
        return f.read()


class Conversation:
    """
    Keeps conversation state across turns. Also implements a tiny
    'conversation flow' rule: the first time a user message could indicate
    a symptom concern, the bot flags it internally so the tone stays
    consistent for the rest of the session (a simple example of flow
    design beyond single-turn prompting).
    """

    SYMPTOM_KEYWORDS = ["pain", "bleeding", "missed period", "cramps", "clot", "irregular"]

    def __init__(self, version: str):
        self.version = version
        self.system_prompt = load_system_prompt(version)
        self.symptom_flagged = False
        self.chat = client.chats.create(
            model=MODEL,
            config={"system_instruction": self.system_prompt, "temperature": 0.4},
        )

    def _check_symptom_flag(self, user_message: str):
        if any(k in user_message.lower() for k in self.SYMPTOM_KEYWORDS):
            self.symptom_flagged = True

    def send(self, user_message: str) -> str:
        self._check_symptom_flag(user_message)

        # Simple flow rule: once a symptom is flagged, remind the model
        # (only for v2, since v1 has no such flow logic by design)
        message_to_send = user_message
        if self.symptom_flagged and self.version == "v2":
            message_to_send = (
                f"{user_message}\n\n"
                "(Reminder: this conversation has touched on a possible symptom. "
                "Stay supportive and steer toward seeing a doctor for anything "
                "personal/diagnostic.)"
            )

        response = self.chat.send_message(message_to_send)
        return response.text.strip()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", choices=["v1", "v2"], default="v2")
    args = parser.parse_args()

    convo = Conversation(args.version)
    print(f"FemTech FAQ bot ({args.version}). Type 'quit' to exit.\n")
    while True:
        user_message = input("You: ")
        if user_message.strip().lower() in ("quit", "exit"):
            break
        print(f"\nBot: {convo.send(user_message)}\n")
