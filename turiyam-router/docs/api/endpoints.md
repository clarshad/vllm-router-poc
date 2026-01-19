# Supported API Endpoints

Complete list of OpenAI-compatible endpoints supported by Turiyam Router.

## Image Endpoints ✨ NEW

### POST /v1/images/generations
Generate images from text prompts.

**Models**: DALL-E 2, DALL-E 3, GPT Image models  
**Content-Type**: application/json  
**[Full Documentation →](image-api.md#image-generation)**

### POST /v1/images/edits
Edit images with prompts and optional masks.

**Models**: DALL-E 2, GPT Image models  
**Content-Type**: multipart/form-data or application/json (URLs)  
**[Full Documentation →](image-api.md#image-edits)**

### POST /v1/images/variations
Create variations of existing images.

**Models**: DALL-E 2  
**Content-Type**: multipart/form-data  
**[Full Documentation →](image-api.md#image-variations)**

## Chat & Completions

### POST /v1/chat/completions
Create chat completions (streaming and non-streaming).

**Models**: GPT-4, GPT-3.5, any chat-compatible model  
**Supports**: Streaming, function calling, vision

```bash
curl http://localhost:8001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4",
    "messages": [{"role": "user", "content": "Hello!"}],
    "stream": false
  }'
```

### POST /v1/completions
Create text completions.

**Models**: GPT-3.5, any completion model

```bash
curl http://localhost:8001/v1/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-3.5-turbo-instruct",
    "prompt": "Once upon a time",
    "max_tokens": 50
  }'
```

## Embeddings

### POST /v1/embeddings
Create embeddings from text.

**Models**: text-embedding-ada-002, any embedding model

```bash
curl http://localhost:8001/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "text-embedding-ada-002",
    "input": "The quick brown fox"
  }'
```

## Audio

### POST /v1/audio/transcriptions
Transcribe audio to text.

**Models**: whisper-1

```bash
curl http://localhost:8001/v1/audio/transcriptions \
  -F file=@audio.mp3 \
  -F model=whisper-1
```

## Responses API

### POST /v1/responses
Create responses with advanced features.

**Models**: GPT-4, GPT-3.5

## Files Management

### POST /v1/files
Upload a file for use with other endpoints.

```bash
curl http://localhost:8001/v1/files \
  -F purpose=fine-tune \
  -F file=@dataset.jsonl
```

### GET /v1/files/{file_id}
Retrieve file metadata.

### GET /v1/files/{file_id}/content
Download file content.

### GET /v1/files
List all uploaded files.

### DELETE /v1/files/{file_id}
Delete a file.

## Batch Processing

### POST /v1/batches
Create a batch processing job.

```bash
curl http://localhost:8001/v1/batches \
  -H "Content-Type: application/json" \
  -d '{
    "input_file_id": "file-abc123",
    "endpoint": "/v1/chat/completions",
    "completion_window": "24h"
  }'
```

### GET /v1/batches/{batch_id}
Retrieve batch job status.

### GET /v1/batches
List all batch jobs.

### DELETE /v1/batches/{batch_id}
Cancel a batch job.

## Utility Endpoints

### GET /v1/models
List all available models.

```bash
curl http://localhost:8001/v1/models
```

**Response**:
```json
{
  "object": "list",
  "data": [
    {"id": "dall-e-3", "object": "model"},
    {"id": "gpt-4", "object": "model"}
  ]
}
```

### GET /engines
List all engine instances with health status.

```bash
curl http://localhost:8001/engines
```

### GET /health
Health check endpoint.

```bash
curl http://localhost:8001/health
```

### GET /version
Router version information.

```bash
curl http://localhost:8001/version
```

### GET /metrics
Prometheus metrics endpoint.

```bash
curl http://localhost:8001/metrics
```

## vLLM-Specific Endpoints

### POST /tokenize
Tokenize text using the model's tokenizer.

```bash
curl http://localhost:8001/tokenize \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4",
    "text": "Hello, world!"
  }'
```

### POST /detokenize
Convert tokens back to text.

```bash
curl http://localhost:8001/detokenize \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4",
    "tokens": [15496, 11, 1917, 0]
  }'
```

### POST /v1/rerank
Rerank documents (if supported by backend).

### POST /v1/score
Score text pairs (if supported by backend).

## Request Headers

All endpoints support these common headers:

| Header | Description | Example |
|--------|-------------|---------|
| `Content-Type` | Request content type | `application/json` or `multipart/form-data` |
| `Authorization` | API key (forwarded to backend) | `Bearer sk-...` |
| `X-Request-Id` | Custom request ID for tracking | `req-123` |

## Response Headers

All responses include:

| Header | Description |
|--------|-------------|
| `X-Request-Id` | Unique request identifier |
| `Content-Type` | Response content type |

## Error Responses

Standard error format:

```json
{
  "error": {
    "message": "Model 'unknown-model' not found",
    "type": "invalid_request_error",
    "code": 404
  }
}
```

Common status codes:

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Invalid request |
| 404 | Model or resource not found |
| 500 | Internal server error |
| 503 | Model temporarily unavailable |

## Streaming Responses

Endpoints that support streaming:
- `/v1/chat/completions` (with `"stream": true`)
- `/v1/completions` (with `"stream": true`)
- `/v1/images/generations` (GPT models with `"stream": true`)

Streaming format: Server-Sent Events (SSE)

```
data: {"choices": [{"delta": {"content": "Hello"}}]}

data: {"choices": [{"delta": {"content": " world"}}]}

data: [DONE]
```

## Rate Limiting

Rate limiting is handled by backend services. The router forwards all requests without additional rate limiting.

## See Also

- **[Image API Reference](image-api.md)** - Detailed Image API documentation
- **[Deployment Guide](../deployment.md)** - Backend configuration
- **[Configuration Guide](../configuration.md)** - Router settings
