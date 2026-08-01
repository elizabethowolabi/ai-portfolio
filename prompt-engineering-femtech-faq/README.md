# FemTech FAQ Assistant — Prompt Engineering Case Study

A small conversational assistant for general menstrual-health/cycle questions,
built specifically to demonstrate **prompt iteration**: a baseline prompt,
documented issues found through testing, a refined version, and a re-test.

See [`PROMPT_EVALUATION.md`](PROMPT_EVALUATION.md) for the full before/after
writeup — that file is really the point of this project.

## Setup

```bash
pip install -r requirements.txt
set GEMINI_API_KEY=your-free-key-here      (Windows Command Prompt)   # https://aistudio.google.com/apikey

python chatbot.py --version v1   # baseline prompt
python chatbot.py --version v2   # refined prompt
```

## Files

- `prompts/v1_system_prompt.txt` — the naive first-draft system prompt.
- `prompts/v2_system_prompt.txt` — the refined prompt (tone, safety scope,
  structure rules).
- `chatbot.py` — runs either version, and implements a tiny conversation-flow
  rule (symptom-keyword flagging) on top of the prompt itself.
- `PROMPT_EVALUATION.md` — the test questions, issues found in v1, and the
  re-test results after v2.

## Example Ouputs

![Example output](example-response1.png)
![Example output](example-response2.png)
![Example output](example-response3.png)
![Example output](example-response4.png)
![Example output](example-response5.png)
![Example output](example-response6.png)

## What I'd improve with more time

- Automate the re-testing (see project 04's test harness) instead of manually
  comparing outputs.
- Expand the test set and add multilingual test cases.
- Add a simple web UI instead of a CLI loop.
