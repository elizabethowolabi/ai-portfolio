# AI Engineering Intern Portfolio

Five small projects built to demonstrate the core areas of an AI Engineering
Intern role: building/testing AI agents, prompt engineering, Python
automation, APIs, and voice AI integration.

All projects run on Google's **free** Gemini API tier (no credit card,
signup at https://aistudio.google.com/apikey using any Google account) so
anyone reviewing this can run them without cost.

| # | Project | Covers |
|---|---------|--------|
| 1 | [`01-agent-with-tools`](01-agent-with-tools) | AI agents, agent frameworks, Python |
| 2 | [`02-prompt-engineering-femtech-faq`](02-prompt-engineering-femtech-faq) | Prompt engineering, conversation flows, testing/documentation |
| 3 | [`03-fastapi-llm-service`](03-fastapi-llm-service) | APIs, FastAPI, databases, AWS/Vercel deployment notes |
| 4 | [`04-prompt-test-harness`](04-prompt-test-harness) | Testing, identifying issues, documenting findings |
| 5 | [`05-voice-ai-pipeline`](05-voice-ai-pipeline) | Voice AI platforms/integrations, automation |

Each project has its own README with setup steps, an explanation of design
choices, and a "what I'd improve with more time" section — being upfront
about the tradeoffs of building fast, and what production-quality work on
top of this would look like.

## Quick start (any project)

```bash
cd 0X-project-name
pip install -r requirements.txt
set GEMINI_API_KEY=your-free-key-here      (Windows Command Prompt)
python <entry_file>.py
```

## Getting a free Gemini API key

1. Go to https://aistudio.google.com/apikey
2. Sign in with any Google account (no credit card needed)
3. Click "Create API key"
4. `set GEMINI_API_KEY=...` in your terminal before running any project
