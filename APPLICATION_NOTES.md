# Notes for the application (not part of the portfolio itself)

## 1. Getting this onto GitHub (satisfies the "Git" requirement)

```bash
cd ai-intern-portfolio
git init
git add .
git commit -m "Initial commit: 5 AI engineering projects"
```

Then create an empty repo on github.com (no README/license, since you
already have one), and:

```bash
git remote add origin https://github.com/<your-username>/ai-intern-portfolio.git
git branch -M main
git push -u origin main
```

Add a `.gitignore` (included) so you don't commit `conversations.db`,
`__pycache__/`, or your API key.

**Never commit your GEMINI_API_KEY.** Set it as an environment variable only.

## 2. Before you submit — actually run each project once

Get a free key at https://aistudio.google.com/apikey, then run each project's
example command and take a screenshot or paste sample output into that
project's README under an "Example output" section. Real, working output
matters far more than the code alone — it proves it actually runs.

## 3. Suggested resume/application bullets

- Built and tested a tool-using AI agent in Python with a JSON-based
  routing layer for tool selection, independent of any single provider's
  function-calling format.
- Designed and iterated on system prompts for a domain-specific assistant,
  documenting before/after test results across tone, safety, and accuracy
  criteria.
- Built a REST API (FastAPI) wrapping an LLM with persistent conversation
  history in SQLite; documented deployment paths for AWS and Vercel.
- Built an automated test harness for evaluating LLM prompt outputs against
  pass/fail criteria, producing a Markdown report.
- Built an end-to-end voice AI pipeline (speech-to-text → LLM →
  text-to-speech) and documented the integration path to production voice
  platforms (Twilio/Vapi).

## 4. If they ask about experience level in an interview

Be straightforward: these are portfolio projects built to learn and
demonstrate the specific skills in the job description, not production
systems. That's a completely normal and honest thing to say for an intern
role — what matters is that you can explain *why* you made each design
choice (which is why every README has a "why this design" and "what I'd
improve" section). Read through those sections again before any interview
so you can talk through tradeoffs confidently.

## 5. Time-box suggestion for today/tomorrow

- Today: get the Gemini key, run all 5 projects once each, fix anything
  that errors on your machine, paste real output into the READMEs.
- Tomorrow morning: push to GitHub, proofread READMEs, write your
  application/cover note referencing 1-2 projects specifically tied to
  their bullet points (e.g. "I built a testing harness specifically
  because your posting mentioned identifying issues and documenting
  findings").
