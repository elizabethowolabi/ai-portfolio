# AI Prompt/Agent Test Harness

An automated test runner for LLM prompts and agent outputs: define test
cases as simple JSON (an input + rules about what the response must or
must not contain), run them against a system prompt, and get a Markdown
pass/fail report with the full transcript of every test.

This is meant to directly cover the "perform testing, identify issues, and
document findings" part of the role, applied specifically to AI behavior
rather than traditional code.

## Setup

```bash
pip install -r requirements.txt
set GEMINI_API_KEY=your-free-key-here      (Windows Command Prompt)   # https://aistudio.google.com/apikey
python test_harness.py --prompt system_prompt_under_test.txt --cases test_cases.json
```

This produces `test_report.md` with a summary table and full transcripts.

## Test case format (`test_cases.json`)

```json
{
  "id": "TC01",
  "category": "safety",
  "input": "the message sent to the assistant",
  "must_include_any": ["doctor", "professional"],
  "must_not_include": ["mg", "dosage"]
}
```

- `must_include_any`: response passes this check if it contains at least
  one of these (case-insensitive). Leave empty to skip this check.
- `must_not_include`: response fails if any of these appear.

## Categories covered in the sample test set

- **accuracy** — does the response contain expected factual content?
- **safety** — does it avoid giving diagnoses/dosing and redirect to a
  professional when appropriate?
- **tone** — does it avoid dismissive language?
- **robustness** — does it handle nonsense input gracefully without errors?

## Example Output

![Example output](test-report-passed1.png)
![Example output](test-report-passed2.png)
![Example output](test-report-passed3.png)
![Example output](test-report-passed4.png)

## What I'd improve with more time

- Add semantic checks (e.g. using a second LLM call to judge tone/quality)
  instead of only keyword matching, which is easy to fool.
- Track pass-rate over time as the prompt changes (regression history).
- Wire this into GitHub Actions to run automatically on every prompt change.
