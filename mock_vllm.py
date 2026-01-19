from fastapi import FastAPI, File, Form, UploadFile
from pydantic import BaseModel
from typing import Optional, List
import time
import base64

app = FastAPI()

class ChatRequest(BaseModel):
    model: str
    messages: list

class ImageGenerationRequest(BaseModel):
    model: str
    prompt: str
    n: Optional[int] = 1
    size: Optional[str] = "1024x1024"
    quality: Optional[str] = "standard"
    response_format: Optional[str] = "url"
    style: Optional[str] = None
    background: Optional[str] = None
    output_format: Optional[str] = None

class ImageEditRequest(BaseModel):
    model: str
    image: str  # URL or data URI
    prompt: str
    mask: Optional[str] = None
    n: Optional[int] = 1
    size: Optional[str] = "1024x1024"
    quality: Optional[str] = "standard"
    response_format: Optional[str] = "url"

# Mock base64 image (1x1 transparent PNG)
MOCK_BASE64_IMAGE = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="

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

@app.post("/v1/images/generations")
def image_generation(req: ImageGenerationRequest):
    """Mock image generation endpoint."""
    time.sleep(0.3)  # simulate image generation latency
    
    response = {
        "created": int(time.time()),
        "data": []
    }
    
    # Generate n images
    for i in range(req.n):
        if req.response_format == "b64_json":
            image_data = {
                "b64_json": MOCK_BASE64_IMAGE
            }
        else:
            image_data = {
                "url": f"https://mock-image-cdn.example.com/generated/{int(time.time())}-{i}.png"
            }
        
        # Add revised_prompt for DALL-E 3
        if req.model == "dall-e-3":
            image_data["revised_prompt"] = f"Mock revised: {req.prompt}"
        
        response["data"].append(image_data)
    
    # Add GPT model specific fields
    if req.model.startswith("gpt-image"):
        response["usage"] = {
            "total_tokens": 100,
            "input_tokens": 50,
            "output_tokens": 50
        }
        if req.background:
            response["background"] = req.background
        if req.output_format:
            response["output_format"] = req.output_format
        response["size"] = req.size
        response["quality"] = req.quality
    
    return response

@app.post("/v1/images/edits")
async def image_edit(
    model: str = Form(...),
    prompt: str = Form(...),
    image: Optional[UploadFile] = File(None),
    mask: Optional[UploadFile] = File(None),
    n: Optional[int] = Form(1),
    size: Optional[str] = Form("1024x1024"),
    quality: Optional[str] = Form("standard"),
    response_format: Optional[str] = Form("url"),
):
    """Mock image edit endpoint - supports both multipart and JSON (URL-based)."""
    time.sleep(0.4)  # simulate image editing latency
    
    response = {
        "created": int(time.time()),
        "data": []
    }
    
    # Generate n edited images
    for i in range(n):
        if response_format == "b64_json":
            image_data = {
                "b64_json": MOCK_BASE64_IMAGE
            }
        else:
            image_data = {
                "url": f"https://mock-image-cdn.example.com/edited/{int(time.time())}-{i}.png"
            }
        
        response["data"].append(image_data)
    
    # Add GPT model specific fields
    if model.startswith("gpt-image"):
        response["usage"] = {
            "total_tokens": 120,
            "input_tokens": 60,
            "output_tokens": 60
        }
        response["size"] = size
        response["quality"] = quality
    
    return response

@app.post("/v1/images/edits/json")
async def image_edit_json(req: ImageEditRequest):
    """Mock image edit endpoint for JSON requests (URL-based images)."""
    time.sleep(0.4)  # simulate image editing latency
    
    response = {
        "created": int(time.time()),
        "data": []
    }
    
    # Generate n edited images
    for i in range(req.n):
        if req.response_format == "b64_json":
            image_data = {
                "b64_json": MOCK_BASE64_IMAGE
            }
        else:
            image_data = {
                "url": f"https://mock-image-cdn.example.com/edited/{int(time.time())}-{i}.png"
            }
        
        response["data"].append(image_data)
    
    # Add GPT model specific fields
    if req.model.startswith("gpt-image"):
        response["usage"] = {
            "total_tokens": 120,
            "input_tokens": 60,
            "output_tokens": 60
        }
        response["size"] = req.size
        response["quality"] = req.quality
    
    return response

@app.post("/v1/images/variations")
async def image_variation(
    model: str = Form(...),
    image: UploadFile = File(...),
    n: Optional[int] = Form(1),
    size: Optional[str] = Form("1024x1024"),
    response_format: Optional[str] = Form("url"),
):
    """Mock image variation endpoint."""
    time.sleep(0.35)  # simulate image variation latency
    
    response = {
        "created": int(time.time()),
        "data": []
    }
    
    # Generate n variations
    for i in range(n):
        if response_format == "b64_json":
            image_data = {
                "b64_json": MOCK_BASE64_IMAGE
            }
        else:
            image_data = {
                "url": f"https://mock-image-cdn.example.com/variation/{int(time.time())}-{i}.png"
            }
        
        response["data"].append(image_data)
    
    return response
