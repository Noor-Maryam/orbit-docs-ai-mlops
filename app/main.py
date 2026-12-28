import json
import time
import uuid
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.config import APP_NAME, APP_VERSION
from app.model import generate_answer

app = FastAPI(title=APP_NAME, version=APP_VERSION)

LOG_FILE = Path("monitoring/requests.jsonl")
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": APP_NAME}

@app.get("/version")
def version():
    return {"service": APP_NAME, "version": APP_VERSION}

@app.post("/ask")
def ask_question(request: QuestionRequest):
    request_id = str(uuid.uuid4())
    start = time.time()
    status = "success"

    try:
        answer = generate_answer(request.question, APP_VERSION)
        return {
            "request_id": request_id,
            "version": APP_VERSION,
            "status": status,
            "question": request.question,
            "answer": answer,
            "latency_ms": round((time.time() - start) * 1000, 2)
        }
    except Exception:
        status = "error"
        raise
    finally:
        record = {
            "request_id": request_id,
            "version": APP_VERSION,
            "status": status,
            "latency_ms": round((time.time() - start) * 1000, 2)
        }
        with LOG_FILE.open("a", encoding="utf-8") as log:
            log.write(json.dumps(record) + "\n")
