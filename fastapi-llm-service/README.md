# AI Chat Service (FastAPI + SQLite)

A small REST API that wraps an LLM call and persists conversation history
per session to a SQLite database.

## Setup

```bash
pip install -r requirements.txt
set GEMINI_API_KEY=your-free-key-here      (Windows Command Prompt)   # https://aistudio.google.com/apikey
uvicorn main:app --reload
```

API docs auto-generated at `http://127.0.0.1:8000/docs`.

## Endpoints

| Method | Path                    | Description                                                                                            |
| ------ | ----------------------- | ------------------------------------------------------------------------------------------------------ |
| POST   | `/chat`                 | Send `{"message": "...", "session_id": "optional"}`, get a reply. New session_id generated if omitted. |
| GET    | `/history/{session_id}` | Full message history for a session.                                                                    |
| GET    | `/sessions`             | List known session ids.                                                                                |
| GET    | `/health`               | Health check.                                                                                          |

## Example

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is a normal luteal phase length?"}'
```

![Example output](v1-vs-v2-comparison1.png)
![Example output](v1-vs-v2-comparison2.png)
![Example output](v1-vs-v2-comparison3.png)
![Example output](v1-vs-v2-comparison4.png)

## Deployment

See [`DEPLOYMENT.md`](DEPLOYMENT.md) for notes on deploying this to Vercel
or AWS (not deployed live yet — documented as next steps).

## What I'd improve with more time

- Swap SQLite for Postgres for real deployment (see DEPLOYMENT.md).
- Add authentication (API key per client).
- Add request/response logging and rate limiting.
- Add automated tests (see project 04 for the testing-harness pattern
  applied to prompts; the same idea extends to API endpoint tests with
  `pytest` + `httpx`).
