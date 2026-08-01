"""
voice_agent.py
A minimal voice-in / voice-out AI pipeline:

    microphone --> speech-to-text --> LLM --> text-to-speech --> speaker

Uses only free/offline components so it costs nothing to run:
- SpeechRecognition (uses the free Google Web Speech API under the hood for
  short audio clips, no API key required for this basic usage)
- pyttsx3 for offline text-to-speech (no internet or key required)
- Google's free Gemini API for the LLM step

For a text-only smoke test without a microphone (e.g. running in a sandbox
or CI), use `--text "your message"` instead of live audio.

Requires: pip install -r requirements.txt
Requires env var: GEMINI_API_KEY
"""

import os
import argparse
from google import genai

MODEL = "gemini-flash-latest"
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

SYSTEM_PROMPT = (
    "You are a friendly voice assistant. Keep answers short (1-3 sentences) "
    "since they will be read aloud."
)


def listen() -> str:
    import speech_recognition as sr
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... speak now.")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        print(f"Speech recognition service error: {e}")
        return ""


def think(user_text: str) -> str:
    response = client.models.generate_content(
        model=MODEL,
        contents=user_text,
        config={"system_instruction": SYSTEM_PROMPT, "temperature": 0.4},
    )
    return response.text.strip()


def speak(text: str):
    import pyttsx3
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def run_once(user_text: str | None, voice_out: bool):
    if user_text is None:
        user_text = listen()
        if not user_text:
            print("Didn't catch that.")
            return
    reply = think(user_text)
    print(f"Assistant: {reply}")
    if voice_out:
        speak(reply)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", help="Skip the microphone and pass text directly.")
    parser.add_argument("--no-voice-out", action="store_true", help="Print only, don't speak the reply.")
    args = parser.parse_args()

    run_once(args.text, voice_out=not args.no_voice_out)
