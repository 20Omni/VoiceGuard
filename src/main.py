"""FastAPI service for VoiceGuard."""
from pathlib import Path
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .safety_engine import audit_transcript

app = FastAPI(title="VoiceGuard API", version="0.1.0")

class Message(BaseModel):
    speaker: str
    text: str

class CallTranscript(BaseModel):
    call_id: str = Field(min_length=1)
    messages: list[Message]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/audit")
def audit(call: CallTranscript):
    return audit_transcript(call.model_dump())

@app.post("/audit/batch")
def audit_batch(calls: list[CallTranscript]):
    return {
        "total_calls": len(calls),
        "results": [audit_transcript(call.model_dump()) for call in calls],
    }

@app.get("/sample")
def sample():
    path = Path(__file__).resolve().parent.parent / "data" / "sample_calls.json"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Sample data not found")
    return json.loads(path.read_text(encoding="utf-8"))
