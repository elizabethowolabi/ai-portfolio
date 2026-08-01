# Voice AI Pipeline (STT → LLM → TTS)

A minimal working voice assistant: microphone input → speech-to-text →
LLM response → text-to-speech output. Built entirely with free/offline
components so there's no cost or API-key friction to demo it.

```
 mic input --> SpeechRecognition (STT) --> Gemini LLM --> pyttsx3 (TTS) --> speaker
```

## Setup

```bash
pip install -r requirements.txt
set GEMINI_API_KEY=your-free-key-here      (Windows Command Prompt)   # https://aistudio.google.com/apikey

# Requires a system audio dependency for PyAudio, e.g. on Debian/Ubuntu:
# sudo apt-get install portaudio19-dev

python voice_agent.py                       # live mic + spoken reply
python voice_agent.py --text "hi there"      # text-only smoke test, no mic needed
python voice_agent.py --text "hi" --no-voice-out   # text in, text out only
```

## Why this architecture

- **SpeechRecognition** uses the free Google Web Speech API for
  short-clip recognition with no key/signup required — good for a demo,
  not meant for production scale.
- **pyttsx3** runs fully offline (uses the OS's built-in speech engine),
  so text-to-speech works with zero API calls or cost.
- The LLM step is a separate function (`think()`), so it's a drop-in swap
  to point at any other model/provider.

## Notes on production voice platforms

The job description mentions "voice platforms" specifically — in a real
product, I'd swap the STT/TTS layer above for a platform like **Twilio
Voice**, **Vapi**, or **Deepgram**, which handle:

- Real phone-call routing (inbound/outbound), not just local mic audio.
- Lower-latency streaming STT/TTS suited to live conversation.
- Built-in interruption handling ("barge-in").

The `think()` function in this project is written so that swap only
touches the input/output layer, not the LLM logic — same pattern used
in real voice-agent integrations.

## Example Outputs

![Example output](voice-demo.png)

## What I'd improve with more time

- Add streaming responses instead of waiting for the full LLM reply
  before speaking.
- Integrate a real voice platform (Twilio/Vapi) for an actual phone-call
  demo instead of local mic/speaker only.
- Add interruption/barge-in handling.
