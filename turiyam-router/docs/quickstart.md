# Quick Start Guide - Turiyam Router Image API

## Setup

1. **Navigate to turiyam-router directory:**
```bash
cd /Users/ini8labs/projects/turiyam_ai/turiyam-router
```

2. **Install dependencies:**
```bash
pip install -e .
```

3. **Start the router:**
```bash
# With static backends
vllm-router --port 8001 \
    --service-discovery static \
    --static-backends "http://localhost:9001" \
    --static-models "dall-e-3" \
    --routing-logic roundrobin
```

## Test the Image Endpoints

### Quick Test Script
```bash
python test_image_api.py
```

### Manual Testing

#### 1. Health Check
```bash
curl http://localhost:8001/health
```

#### 2. Image Generation
```bash
curl -X POST http://localhost:8001/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{
    "model": "dall-e-3",
    "prompt": "A beautiful sunset over mountains",
    "n": 1,
    "size": "1024x1024",
    "quality": "hd"
  }'
```

#### 3. Image Edit (requires image file)
```bash
curl -X POST http://localhost:8001/v1/images/edits \
  -F image=@your_image.png \
  -F prompt="Add a rainbow" \
  -F size="1024x1024"
```

#### 4. Image Variation (requires image file)
```bash
curl -X POST http://localhost:8001/v1/images/variations \
  -F image=@your_image.png \
  -F n=2 \
  -F size="512x512"
```

## Using OpenAI Python SDK

```python
import openai

# Configure client
client = openai.OpenAI(
    base_url="http://localhost:8001/v1",
    api_key="dummy"  # Use your actual key if backend requires it
)

# Generate image
response = client.images.generate(
    model="dall-e-3",
    prompt="A serene mountain landscape",
    size="1024x1024",
    quality="hd",
    n=1
)

print(response.data[0].url)

# Edit image
with open("original.png", "rb") as image_file:
    response = client.images.edit(
        model="dall-e-2",
        image=image_file,
        prompt="Add clouds",
        size="1024x1024"
    )
    print(response.data[0].url)

# Create variation
with open("source.png", "rb") as image_file:
    response = client.images.create_variation(
        model="dall-e-2",
        image=image_file,
        n=2,
        size="512x512"
    )
    for img in response.data:
        print(img.url)
```

## Verify Setup

Check all endpoints are available:
```bash
# List all available models
curl http://localhost:8001/v1/models

# Check router version
curl http://localhost:8001/version

# View metrics
curl http://localhost:8001/metrics
```

## Common Backend Configurations

### Local DALL-E Backend
```bash
vllm-router --port 8001 \
    --service-discovery static \
    --static-backends "http://localhost:9001" \
    --static-models "dall-e-3" \
    --static-model-types "image" \
    --routing-logic roundrobin
```

### Multiple Image Backends
```bash
vllm-router --port 8001 \
    --service-discovery static \
    --static-backends "http://backend1:8000,http://backend2:8000" \
    --static-models "dall-e-3,gpt-image-1" \
    --static-model-types "image,image" \
    --routing-logic roundrobin
```

### Kubernetes Deployment
```bash
vllm-router --port 8001 \
    --service-discovery k8s \
    --k8s-namespace default \
    --k8s-label-selector "app=image-gen" \
    --k8s-port 8000 \
    --routing-logic roundrobin
```

## Troubleshooting

### Router won't start
- Check if port 8001 is already in use: `lsof -i :8001`
- Verify backend URLs are accessible
- Check logs for specific errors

### Endpoints return 404
- Ensure `images_router` is imported and registered in `app.py`
- Restart the router after code changes

### Backend connection errors
- Verify backend is running: `curl http://backend:8000/health`
- Check firewall/network settings
- Ensure service discovery is configured correctly

## Next Steps

- Read full documentation: [README.md](README.md)
- Review implementation details: [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)
- Check original vLLM docs: [README_vllm_original.md](README_vllm_original.md)
