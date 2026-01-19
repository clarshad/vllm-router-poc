# Testing Guide

Guide for running tests and validating Turiyam Router functionality.

## Test Suite Overview

The router includes comprehensive tests for:
- ✅ Image API endpoints (generation, edits, variations)
- ✅ Multipart/form-data handling
- ✅ JSON request processing
- ✅ Content-type detection
- ✅ Error handling
- ✅ Request forwarding

## Running Tests

### Quick Start

```bash
# Install test dependencies
pip install -e .[test]

# Run all tests
pytest

# Run with coverage
pytest --cov=vllm_router --cov-report=html

# Run specific test file
pytest tests/test_image_api_multipart.py

# Run with verbose output
pytest -v
```

### Test Organization

```
tests/
├── test_image_api.py              # Basic image API tests
├── test_image_api_multipart.py    # Multipart/form-data tests
├── test_routing.py                # Routing logic tests
├── test_service_discovery.py      # Service discovery tests
└── integration/
    └── test_end_to_end.py         # Full integration tests
```

## Unit Tests

### Image API Tests

```bash
# Test image generation
pytest tests/test_image_api.py::TestImageGenerationAPI -v

# Test image edits
pytest tests/test_image_api.py::TestImageEditsAPI -v

# Test image variations
pytest tests/test_image_api.py::TestImageVariationsAPI -v
```

### Multipart Support Tests

```bash
# Test multipart handling
pytest tests/test_image_api_multipart.py -v

# Test specific scenarios
pytest tests/test_image_api_multipart.py::TestContentTypeHandling -v
```

## Integration Tests

### Prerequisites

1. **Start backend services**:

```bash
# Using docker-compose
cd backends/
docker-compose up -d

# Or manually start vLLM servers
vllm serve dall-e-3 --port 8000 &
vllm serve gpt-4 --port 8001 &
```

2. **Start router**:

```bash
vllm-router \
  --port 8001 \
  --service-discovery static \
  --static-backends "http://localhost:8000,http://localhost:8001" \
  --static-models "dall-e-3,gpt-4"
```

### Running Integration Tests

```bash
# Full end-to-end tests
pytest tests/integration/ -v

# Test with real backends
pytest tests/integration/ --backend-url http://localhost:8001
```

## Manual Testing

### Test Image Generation

```bash
# Generate image
curl -X POST http://localhost:8001/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{
    "model": "dall-e-3",
    "prompt": "A test image",
    "n": 1,
    "size": "1024x1024"
  }'
```

### Test Image Edit (File Upload)

```bash
# Create a test image
convert -size 512x512 xc:blue test.png

# Edit image
curl -X POST http://localhost:8001/v1/images/edits \
  -F image=@test.png \
  -F model=dall-e-2 \
  -F prompt="Add a red circle" \
  -F n=1
```

### Test Image Variation

```bash
# Create variation
curl -X POST http://localhost:8001/v1/images/variations \
  -F image=@test.png \
  -F model=dall-e-2 \
  -F n=2 \
  -F size=512x512
```

### Test Chat Completion

```bash
# Chat completion
curl -X POST http://localhost:8001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

## Test Data

### Creating Test Images

```python
from PIL import Image
import io

# Create test PNG
img = Image.new('RGB', (512, 512), color='blue')
img.save('test.png')

# Create mask (transparent areas indicate edit regions)
mask = Image.new('RGBA', (512, 512), color=(255, 255, 255, 0))
mask.save('mask.png')
```

### Test Prompts

Good test prompts for image generation:
- "A serene mountain landscape at sunset"
- "A cute baby sea otter"
- "Abstract geometric patterns in blue and gold"
- "A professional headshot photo"

## Performance Testing

### Load Testing

```bash
# Install load testing tools
pip install locust

# Create locustfile.py
cat > locustfile.py << 'EOF'
from locust import HttpUser, task, between

class RouterUser(HttpUser):
    wait_time = between(1, 3)
    
    @task
    def generate_image(self):
        self.client.post("/v1/images/generations", json={
            "model": "dall-e-3",
            "prompt": "A test image",
            "n": 1
        })
    
    @task
    def chat_completion(self):
        self.client.post("/v1/chat/completions", json={
            "model": "gpt-4",
            "messages": [{"role": "user", "content": "Hi"}]
        })
EOF

# Run load test
locust -f locustfile.py --host http://localhost:8001
```

### Stress Testing

```bash
# Using Apache Bench
ab -n 1000 -c 10 -p request.json -T application/json \
   http://localhost:8001/v1/images/generations
```

## Validation Tests

### Content-Type Validation

```python
import pytest
from fastapi.testclient import TestClient

def test_json_content_type(client):
    """Test JSON requests are handled correctly."""
    response = client.post(
        "/v1/images/generations",
        headers={"Content-Type": "application/json"},
        json={"model": "dall-e-3", "prompt": "Test"}
    )
    assert response.status_code in [200, 404, 503]

def test_multipart_content_type(client):
    """Test multipart requests are handled correctly."""
    files = {"image": ("test.png", create_test_image(), "image/png")}
    data = {"model": "dall-e-2", "prompt": "Test"}
    response = client.post("/v1/images/edits", files=files, data=data)
    # Should NOT return 400 "body is not JSON parsable"
    assert response.status_code != 400 or "JSON" not in response.json()["error"]
```

### Error Handling Tests

```python
def test_missing_model(client):
    """Test error response for missing model."""
    response = client.post(
        "/v1/images/generations",
        json={"prompt": "Test"}
    )
    assert response.status_code == 400
    assert "model" in response.json()["error"].lower()

def test_model_not_found(client):
    """Test error response for unavailable model."""
    response = client.post(
        "/v1/images/generations",
        json={"model": "nonexistent-model", "prompt": "Test"}
    )
    assert response.status_code == 404
    assert "not found" in response.json()["error"].lower()
```

## Debugging Tests

### Verbose Output

```bash
# Show print statements
pytest -s

# Show detailed test info
pytest -vv

# Show local variables on failure
pytest -l

# Stop on first failure
pytest -x
```

### Debug Mode

```python
# Add breakpoint in test
def test_something(client):
    response = client.post("/v1/images/generations", json={...})
    import pdb; pdb.set_trace()  # Debugger
    assert response.status_code == 200
```

### Logging

```bash
# Enable debug logging during tests
export LOG_LEVEL=DEBUG
pytest tests/
```

## Continuous Integration

### GitHub Actions

Create `.github/workflows/test.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      
      - name: Install dependencies
        run: |
          pip install -e .[test]
      
      - name: Run tests
        run: |
          pytest --cov=vllm_router --cov-report=xml
      
      - name: Upload coverage
        uses: codecov/codecov-action@v2
```

## Test Coverage

### Generate Coverage Report

```bash
# Run with coverage
pytest --cov=vllm_router --cov-report=html

# View report
open htmlcov/index.html
```

### Coverage Goals

Target coverage levels:
- Overall: > 80%
- Critical paths (routing, request handling): > 95%
- New features (image API): 100%

## Mock Backends

For testing without real backends:

```python
from unittest.mock import Mock, patch

@patch('vllm_router.services.request_service.request.process_request')
def test_with_mock_backend(mock_process):
    """Test with mocked backend response."""
    mock_process.return_value = {
        "data": [{"url": "https://example.com/image.png"}]
    }
    
    response = client.post("/v1/images/generations", json={
        "model": "dall-e-3",
        "prompt": "Test"
    })
    
    assert response.status_code == 200
    assert mock_process.called
```

## Regression Testing

### Test Checklist

Before each release, verify:
- [ ] All image API endpoints work
- [ ] File uploads handle correctly
- [ ] JSON requests process correctly
- [ ] Multiple file uploads work (GPT models)
- [ ] URL-based image inputs work
- [ ] Error responses are correct
- [ ] Request IDs are tracked
- [ ] Metrics are exported
- [ ] Health checks pass

### Automated Regression Suite

```bash
# Run full regression suite
pytest tests/ -m regression

# Mark tests as regression tests
@pytest.mark.regression
def test_critical_functionality():
    pass
```

## See Also

- **[Development Guide](implementation.md)** - Architecture details
- **[API Reference](../api/endpoints.md)** - API documentation
- **[Deployment Guide](../deployment.md)** - Production setup
