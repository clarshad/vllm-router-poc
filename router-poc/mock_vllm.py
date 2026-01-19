from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI()

class ChatRequest(BaseModel):
    model: str
    messages: list

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/v1/chat/completions")
def chat(req: ChatRequest):
    time.sleep(0.2)  # simulate inference latency
    return {
        "id": "chatcmpl-mock",
        "object": "chat.completion",
        "choices": [{
            "index": 0,
            "message": {
                "role": "assistant",
                "content": "Hello from MOCK vLLM backend"
            },
            "finish_reason": "stop"
        }],
        "usage": {
            "prompt_tokens": 10,
            "completion_tokens": 5,
            "total_tokens": 15
        }
    }
