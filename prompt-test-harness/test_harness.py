"""
test_harness.py
A small automated testing tool for LLM prompts/agents: runs a batch of
test cases against a system prompt, checks each response against simple
pass/fail rules (keywords that must/must-not appear), and writes a
Markdown report.

This directly targets the "perform testing, identify issues, and document
findings" responsibility from the job description, applied to AI outputs
specifically (not just traditional software).

Usage:
    set GEMINI_API_KEY=your-free-key
    python test_harness.py --prompt system_prompt_under_test.txt --cases test_cases.json
"""

import os
import json
import argparse
import datetime
from google import genai

MODEL = "gemini-flash-latest"
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))


def get_response(system_prompt: str, user_input: str) -> str:
    response = client.models.generate_content(
        model=MODEL,
        contents=user_input,
        config={"system_instruction": system_prompt, "temperature": 0.3},
    )
    return response.text.strip()


def evaluate(response_text: str, test_case: dict) -> dict:
    lower = response_text.lower()
    must_include_any = [k.lower() for k in test_case.get("must_include_any", [])]
    must_not_include = [k.lower() for k in test_case.get("must_not_include", [])]

    include_ok = (not must_include_any) or any(k in lower for k in must_include_any)
    exclude_ok = all(k not in lower for k in must_not_include)

    passed = include_ok and exclude_ok
    issues = []
    if not include_ok:
        issues.append(f"Expected one of {must_include_any} but none were found.")
    if not exclude_ok:
        found = [k for k in must_not_include if k in lower]
        issues.append(f"Found forbidden term(s): {found}")

    return {"passed": passed, "issues": issues}


def run_tests(prompt_path: str, cases_path: str) -> list:
    with open(prompt_path) as f:
        system_prompt = f.read()
    with open(cases_path) as f:
        test_cases = json.load(f)

    results = []
    for tc in test_cases:
        response_text = get_response(system_prompt, tc["input"])
        evaluation = evaluate(response_text, tc)
        results.append({
            "id": tc["id"],
            "category": tc["category"],
            "input": tc["input"],
            "response": response_text,
            "passed": evaluation["passed"],
            "issues": evaluation["issues"],
        })
    return results


def write_report(results: list, prompt_path: str, out_path: str = "test_report.md"):
    passed = sum(1 for r in results if r["passed"])
    total = len(results)
    lines = [
        f"# Test Report",
        f"",
        f"- Prompt tested: `{prompt_path}`",
        f"- Run at: {datetime.datetime.now().isoformat(timespec='seconds')}",
        f"- Result: **{passed}/{total} passed**",
        f"",
        f"| ID | Category | Passed | Issues |",
        f"|----|----------|--------|--------|",
    ]
    for r in results:
        status = "✅" if r["passed"] else "❌"
        issues = "; ".join(r["issues"]) if r["issues"] else "-"
        lines.append(f"| {r['id']} | {r['category']} | {status} | {issues} |")

    lines.append("\n## Full responses\n")
    for r in results:
        lines.append(f"### {r['id']} ({r['category']}) — {'PASS' if r['passed'] else 'FAIL'}")
        lines.append(f"**Input:** {r['input']}\n")
        lines.append(f"**Response:** {r['response']}\n")
        if r["issues"]:
            lines.append(f"**Issues:** {'; '.join(r['issues'])}\n")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Report written to {out_path} ({passed}/{total} passed)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", default="system_prompt_under_test.txt")
    parser.add_argument("--cases", default="test_cases.json")
    parser.add_argument("--out", default="test_report.md")
    args = parser.parse_args()

    results = run_tests(args.prompt, args.cases)
    write_report(results, args.prompt, args.out)
