"""
main.py
A small FastAPI service that wraps an LLM call and persists conversation
history to SQLite, per session.

Run locally:
    uvicorn main:app --reload

Endpoints:
    POST /chat            -> send a message, get a reply (persisted)
    GET  /history/{sid}    -> get full history for a session
    GET  /sessions         -> list known session ids
    GET  /health           -> health check
"""

import os
import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai

import database

MODEL = "gemini-flash-latest"
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

app = FastAPI(title="AI Chat Service", version="1.0.0")


@app.on_event("startup")
def startup():
    database.init_db()


class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


class ChatResponse(BaseModel):
    session_id: str
    reply: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="message cannot be empty")

    session_id = req.session_id or str(uuid.uuid4())

    history = database.get_history(session_id)
    # Gemini expects roles "user" and "model" (not "assistant")
    contents = [
        {"role": "model" if h["role"] == "assistant" else "user", "parts": [{"text": h["content"]}]}
        for h in history
    ]
    contents.append({"role": "user", "parts": [{"text": req.message}]})

    database.log_message(session_id, "user", req.message)

    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config={"temperature": 0.4},
    )
    reply = response.text.strip()

    database.log_message(session_id, "assistant", reply)

    return ChatResponse(session_id=session_id, reply=reply)


@app.get("/history/{session_id}")
def history(session_id: str):
    rows = database.get_history(session_id)
    if not rows:
        raise HTTPException(status_code=404, detail="session not found")
    return {"session_id": session_id, "messages": rows}


@app.get("/sessions")
def sessions():
    return {"sessions": database.list_sessions()}
