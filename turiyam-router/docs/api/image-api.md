# OpenAI Image API - Quick Reference

## ✅ What's Implemented

All three OpenAI Image API endpoints are fully implemented and OpenAI-compatible:

1. **POST /v1/images/generations** - Generate images from text prompts
2. **POST /v1/images/edits** - Edit images with prompts (file upload or URL)
3. **POST /v1/images/variations** - Create variations of images (file upload)

## 🚀 Quick Start

### Using OpenAI Python SDK

```python
import openai

# Point to your router
client = openai.OpenAI(base_url="http://localhost:8001/v1")

# Generate image
response = client.images.generate(
    model="dall-e-3",
    prompt="A beautiful sunset",
    n=1
)

# Edit image (file)
response = client.images.edit(
    model="dall-e-2",
    image=open("photo.png", "rb"),
    prompt="Add a rainbow"
)

# Edit image (URL - GPT models)
response = client.images.edit(
    model="gpt-image-1.5",
    image="https://example.com/photo.png",
    prompt="Make it colorful"
)

# Create variation
response = client.images.create_variation(
    image=open("source.png", "rb"),
    n=2
)
```

### Using cURL

**Generate:**
```bash
curl http://localhost:8001/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{
    "model": "dall-e-3",
    "prompt": "A sunset over mountains",
    "n": 1,
    "size": "1024x1024"
  }'
```

**Edit (file upload):**
```bash
curl http://localhost:8001/v1/images/edits \
  -F image=@original.png \
  -F mask=@mask.png \
  -F model=dall-e-2 \
  -F prompt="Add flowers" \
  -F n=1
```

**Edit (multiple images - GPT models):**
```bash
curl http://localhost:8001/v1/images/edits \
  -F model=gpt-image-1.5 \
  -F "image[]=@item1.png" \
  -F "image[]=@item2.png" \
  -F "prompt=Create a composition"
```

**Variation:**
```bash
curl http://localhost:8001/v1/images/variations \
  -F image=@source.png \
  -F model=dall-e-2 \
  -F n=3 \
  -F size=512x512
```

## 📋 Supported Parameters

### Image Generations

| Parameter | Type | Models | Description |
|-----------|------|--------|-------------|
| `prompt` | string | All | Text description (required) |
| `model` | string | All | dall-e-2, dall-e-3, gpt-image-1.x |
| `n` | int | All | Number of images (1-10) |
| `size` | string | All | Image dimensions |
| `quality` | string | dall-e-3, GPT | standard, hd, high, medium, low |
| `style` | string | dall-e-3 | vivid, natural |
| `response_format` | string | dall-e-2/3 | url, b64_json |
| `background` | string | GPT | transparent, opaque, auto |
| `output_format` | string | GPT | png, jpeg, webp |

### Image Edits

| Parameter | Type | Models | Description |
|-----------|------|--------|-------------|
| `image` | file/URL | All | Image file or URL (required) |
| `prompt` | string | All | Edit instructions (required) |
| `mask` | file | All | Transparency mask (optional) |
| `model` | string | All | dall-e-2, gpt-image-1.x |
| `n` | int | All | Number of variations |
| `size` | string | All | Image dimensions |
| `quality` | string | GPT | auto, high, medium, low, standard |
| `input_fidelity` | string | gpt-image-1 | high, low |
| `background` | string | GPT | transparent, opaque, auto |

### Image Variations

| Parameter | Type | Models | Description |
|-----------|------|--------|-------------|
| `image` | file | dall-e-2 | Source image (required) |
| `model` | string | dall-e-2 | Model selection |
| `n` | int | dall-e-2 | Number of variations (1-10) |
| `size` | string | dall-e-2 | 256x256, 512x512, 1024x1024 |
| `response_format` | string | dall-e-2 | url, b64_json |

## 🎯 Model-Specific Features

### DALL-E 2
- ✅ Image generation
- ✅ Image edits (single file only)
- ✅ Image variations
- ⚠️ File uploads only (no URLs)
- ⚠️ Square PNG < 4MB

### DALL-E 3
- ✅ Image generation
- ✅ Advanced quality (hd)
- ✅ Style control (vivid/natural)
- ❌ No edits or variations

### GPT Image Models (gpt-image-1, gpt-image-1-mini, gpt-image-1.5)
- ✅ Image generation
- ✅ Image edits
- ✅ Multiple images (up to 16)
- ✅ URL-based inputs
- ✅ Advanced controls (background, fidelity)
- ✅ Streaming support
- ✅ PNG/WebP/JPG < 50MB

## 🔧 Content-Type Headers

**JSON Requests** (generation, URL-based edits):
```
Content-Type: application/json
```

**Multipart Requests** (file uploads):
```
Content-Type: multipart/form-data
```

Router auto-detects and handles both.

## 📦 Response Format

**Success Response:**
```json
{
  "created": 1713833628,
  "data": [
    {
      "url": "https://...",           // Or b64_json
      "revised_prompt": "..."         // DALL-E 3 only
    }
  ]
}
```

**GPT Models Also Return:**
```json
{
  "usage": {
    "total_tokens": 100,
    "input_tokens": 50,
    "output_tokens": 50
  },
  "background": "transparent",
  "output_format": "png",
  "size": "1024x1024",
  "quality": "high"
}
```

## 🐛 Error Handling

**Missing Model:**
```json
{
  "error": "Invalid request: missing 'model' in request body."
}
```

**Model Not Found:**
```json
{
  "error": "Model 'dall-e-3' not found. Available models can be listed at /v1/models."
}
```

**Model Unavailable:**
```json
{
  "error": "Model 'dall-e-3' is temporarily unavailable. Please try again later."
}
```

## 🔍 Monitoring

**Request ID Tracking:**
All responses include `X-Request-Id` header for tracing.

**Metrics Endpoint:**
```bash
curl http://localhost:8001/metrics
```

**Health Check:**
```bash
curl http://localhost:8001/health
```

## 📚 Additional Resources

- [README.md](README.md) - Complete documentation
- [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) - Technical details
- [DEPLOYMENT.md](DEPLOYMENT.md) - Docker & Kubernetes deployment
- [MULTIPART_IMPLEMENTATION.md](MULTIPART_IMPLEMENTATION.md) - Implementation details
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference/images)

## 💡 Tips

1. **Use URL inputs** (GPT models) for remote images to avoid upload overhead
2. **Set quality parameter** appropriately - `hd` for DALL-E 3, `high` for GPT models
3. **Monitor request IDs** for debugging and tracing
4. **Check /v1/models** endpoint to see available models
5. **Use masks** for precise edits - transparent areas indicate edit regions
6. **Backend timeout** - Adjust for large files or complex generations
