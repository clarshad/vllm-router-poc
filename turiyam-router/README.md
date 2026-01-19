# Turiyam Router

> **OpenAI-compatible AI router with full Image API support**

Built from [vllm_router](https://github.com/vllm-project/production-stack/tree/main/src/vllm_router), this enhanced router adds complete OpenAI Image API implementation with multipart/form-data file upload support.

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

## ✨ Features

- **🎨 Complete Image API Support** - All OpenAI Image endpoints (generation, edits, variations)
- **📁 File Upload Support** - Multipart/form-data for DALL-E & GPT image models
- **🔄 Smart Routing** - Round-robin, session-based, prefix-aware, KV-aware routing
- **🔍 Service Discovery** - Automatic backend discovery via Kubernetes or static configuration
- **📊 Observability** - Prometheus metrics, request tracing, health checks
- **🎯 OpenAI Compatible** - Drop-in replacement for OpenAI API endpoints
- **⚡ Production Ready** - Docker & Kubernetes deployment, semantic caching, batch processing

## 🚀 Quick Start

### Installation

```bash
# Clone or copy turiyam-router directory
cd turiyam-router

# Install dependencies
pip install -e .

# Or with semantic cache support
pip install -e .[semantic_cache]
```

### Running

```bash
# With static backends
vllm-router \
  --port 8001 \
  --service-discovery static \
  --static-backends "http://localhost:8000,http://localhost:8001" \
  --static-models "dall-e-3,gpt-4" \
  --routing-logic roundrobin

# With Kubernetes service discovery
vllm-router \
  --port 8001 \
  --service-discovery k8s \
  --k8s-namespace default \
  --k8s-label-selector "app=vllm-backend"
```

### Docker

```bash
# Build and run
docker build -t turiyam-router:latest .
docker-compose up -d
```

### Kubernetes

```bash
# Deploy with service discovery
kubectl apply -f k8s-deployment.yaml

# Or with static backends
kubectl apply -f k8s-static-deployment.yaml
```

## 📖 Documentation

### Getting Started
- **[Quick Start Guide](docs/quickstart.md)** - Get up and running in 5 minutes
- **[Deployment Guide](docs/deployment.md)** - Docker, Kubernetes, and cloud deployments

### API Reference
- **[Image API Reference](docs/api/image-api.md)** - Complete Image API documentation
- **[Supported Endpoints](docs/api/endpoints.md)** - All supported OpenAI endpoints

### Development
- **[Implementation Guide](docs/development/implementation.md)** - Architecture and implementation details
- **[Multipart Support](docs/development/multipart.md)** - File upload implementation
- **[Testing Guide](docs/development/testing.md)** - Running tests

## 💡 Usage Examples

### Using OpenAI Python SDK

```python
import openai

client = openai.OpenAI(base_url="http://localhost:8001/v1")

# Generate image
response = client.images.generate(
    model="dall-e-3",
    prompt="A serene mountain landscape at sunset",
    n=1,
    size="1024x1024"
)

# Edit image (file upload)
response = client.images.edit(
    model="dall-e-2",
    image=open("photo.png", "rb"),
    prompt="Add a rainbow in the sky"
)

# Edit image (URL - GPT models)
response = client.images.edit(
    model="gpt-image-1.5",
    image="https://example.com/photo.png",
    prompt="Make it more colorful"
)

# Chat completion
response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Hello!"}]
)
```

### Using cURL

```bash
# Generate image
curl http://localhost:8001/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{"model": "dall-e-3", "prompt": "A sunset", "n": 1}'

# Edit image with file upload
curl http://localhost:8001/v1/images/edits \
  -F image=@photo.png \
  -F model=dall-e-2 \
  -F prompt="Add a rainbow"

# Chat completion
curl http://localhost:8001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-4", "messages": [{"role": "user", "content": "Hello"}]}'
```

## 🎯 Supported Models

### Image Models
- **DALL-E 2** - Image generation, edits, variations
- **DALL-E 3** - High-quality image generation
- **GPT Image Models** - gpt-image-1, gpt-image-1-mini, gpt-image-1.5

### Text Models
- **GPT-4** - Chat and completions
- **GPT-3.5** - Chat and completions
- Any vLLM-compatible model

## 🏗️ Architecture

```
Client Requests
      ↓
Turiyam Router (FastAPI)
      ├── Service Discovery (K8s/Static)
      ├── Routing Logic (Round-robin/Session/KVaware)
      ├── Image API (generations/edits/variations)
      ├── Chat API (completions)
      └── Files & Batches API
      ↓
Backend Pool (vLLM/OpenAI-compatible servers)
```

## 📊 Monitoring

```bash
# Health check
curl http://localhost:8001/health

# Prometheus metrics
curl http://localhost:8001/metrics

# List available models
curl http://localhost:8001/v1/models

# Engine stats
curl http://localhost:8001/engines
```

## 🔧 Configuration

Key configuration options:

| Option | Description | Default |
|--------|-------------|---------|
| `--port` | Server port | 8001 |
| `--service-discovery` | static or k8s | static |
| `--routing-logic` | roundrobin, session, kvaware, prefixaware | roundrobin |
| `--static-backends` | Comma-separated backend URLs | - |
| `--k8s-label-selector` | Kubernetes pod selector | - |

See [Configuration Guide](docs/configuration.md) for complete options.

## 🤝 Contributing

Contributions welcome! Please see:
- [Development Guide](docs/development/implementation.md)
- [Testing Guide](docs/development/testing.md)

## 📜 License

Apache License 2.0

## 🙏 Acknowledgments

Built on top of [vLLM Production Stack](https://github.com/vllm-project/production-stack) router.

Extended by Turiyam AI for complete OpenAI Image API support.

## 📞 Support

- **Documentation**: [docs/](docs/)
- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions

---

**[Getting Started](docs/quickstart.md)** • **[API Reference](docs/api/)** • **[Deployment](docs/deployment.md)** • **[Development](docs/development/)**
