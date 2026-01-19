# Configuration Guide

Complete configuration reference for Turiyam Router.

## Command-Line Options

### Service Discovery

#### Static Backends

```bash
vllm-router \
  --service-discovery static \
  --static-backends "http://backend1:8000,http://backend2:8000" \
  --static-models "dall-e-3,gpt-4" \
  --static-model-types "image,chat" \
  --static-backend-health-checks
```

**Options**:
- `--static-backends` - Comma-separated list of backend URLs
- `--static-models` - Comma-separated list of model names
- `--static-model-types` - Model types (chat, image, embedding, etc.)
- `--static-backend-health-checks` - Enable health checking

#### Kubernetes Service Discovery

```bash
vllm-router \
  --service-discovery k8s \
  --k8s-namespace default \
  --k8s-label-selector "app=vllm-backend" \
  --k8s-port 8000
```

**Options**:
- `--k8s-namespace` - Kubernetes namespace
- `--k8s-label-selector` - Pod label selector
- `--k8s-port` - Backend port number

### Routing Logic

```bash
vllm-router --routing-logic roundrobin
```

**Available strategies**:

| Strategy | Description | Use Case |
|----------|-------------|----------|
| `roundrobin` | Distribute evenly across backends | General load balancing |
| `session` | Route by session ID | Stateful applications |
| `kvaware` | KV cache-aware routing | Optimized inference |
| `prefixaware` | Prefix tree-based routing | Shared prompts |

#### Session-Based Routing

```bash
vllm-router \
  --routing-logic session \
  --session-key "X-Session-Id"
```

**Options**:
- `--session-key` - Header key for session ID (default: `X-Session-Id`)

### Server Configuration

```bash
vllm-router \
  --host 0.0.0.0 \
  --port 8001
```

**Options**:
- `--host` - Bind address (default: `0.0.0.0`)
- `--port` - Server port (default: `8001`)

### Monitoring & Observability

```bash
vllm-router \
  --engine-stats-interval 30 \
  --request-stats-window 60 \
  --log-stats
```

**Options**:
- `--engine-stats-interval` - Stats collection interval in seconds (default: 30)
- `--request-stats-window` - Stats window size in seconds (default: 60)
- `--log-stats` - Enable periodic stats logging to console

### Advanced Options

```bash
vllm-router \
  --dynamic-config-yaml config.yaml \
  --sentry-dsn "https://..." \
  --feature-gates "feature1,feature2"
```

**Options**:
- `--dynamic-config-yaml` - Path to dynamic YAML configuration
- `--sentry-dsn` - Sentry error reporting DSN
- `--feature-gates` - Comma-separated list of experimental features

## Environment Variables

Set configuration via environment variables:

```bash
export HOST=0.0.0.0
export PORT=8001
export SERVICE_DISCOVERY=static
export STATIC_BACKENDS="http://backend1:8000,http://backend2:8000"
export STATIC_MODELS="dall-e-3,gpt-4"
export ROUTING_LOGIC=roundrobin
export ENGINE_STATS_INTERVAL=30
export LOG_STATS=false
```

**All options** can be set as environment variables using uppercase names with underscores.

## Configuration File

### Dynamic Configuration (YAML)

Create `config.yaml`:

```yaml
service_discovery:
  type: static
  static:
    backends:
      - url: http://backend1:8000
        models: [dall-e-3, gpt-4]
        model_types: [image, chat]
      - url: http://backend2:8000
        models: [gpt-3.5-turbo]
        model_types: [chat]

routing:
  logic: roundrobin
  session_key: X-Session-Id

monitoring:
  engine_stats_interval: 30
  request_stats_window: 60
  log_stats: true

server:
  host: 0.0.0.0
  port: 8001

model_aliases:
  gpt4: gpt-4-turbo
  dalle: dall-e-3
```

Load configuration:

```bash
vllm-router --dynamic-config-yaml config.yaml
```

## Docker Configuration

### Environment Variables in docker-compose.yml

```yaml
version: '3.8'
services:
  turiyam-router:
    image: turiyam-router:latest
    environment:
      - SERVICE_DISCOVERY=static
      - STATIC_BACKENDS=http://backend1:8000,http://backend2:8000
      - STATIC_MODELS=dall-e-3,gpt-4
      - ROUTING_LOGIC=roundrobin
      - PORT=8001
      - ENGINE_STATS_INTERVAL=30
      - LOG_STATS=true
    ports:
      - "8001:8001"
      - "29000:29000"  # Metrics port
```

### Docker Build Arguments

```bash
docker build \
  --build-arg INSTALL_OPTIONAL_DEP=semantic_cache \
  -t turiyam-router:latest .
```

## Kubernetes Configuration

### ConfigMap

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: turiyam-router-config
data:
  SERVICE_DISCOVERY: "k8s"
  K8S_NAMESPACE: "default"
  K8S_LABEL_SELECTOR: "app=vllm-backend"
  K8S_PORT: "8000"
  ROUTING_LOGIC: "roundrobin"
  ENGINE_STATS_INTERVAL: "30"
  LOG_STATS: "false"
```

### Deployment with ConfigMap

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: turiyam-router
spec:
  template:
    spec:
      containers:
      - name: router
        image: turiyam-router:latest
        envFrom:
        - configMapRef:
            name: turiyam-router-config
```

## Model Aliases

Define aliases for model names:

```bash
vllm-router \
  --service-discovery static \
  --static-backends "http://backend:8000" \
  --static-models "gpt-4-turbo-2024-04-09" \
  --model-aliases "gpt4:gpt-4-turbo-2024-04-09"
```

Or via configuration file:

```yaml
model_aliases:
  gpt4: gpt-4-turbo-2024-04-09
  dalle: dall-e-3
  embedding: text-embedding-ada-002
```

Usage:

```python
# Client can use alias
client.chat.completions.create(
    model="gpt4",  # Resolves to gpt-4-turbo-2024-04-09
    messages=[...]
)
```

## Semantic Cache Configuration

Enable semantic caching:

```bash
# Install with semantic cache support
pip install -e .[semantic_cache]

# Configure cache
vllm-router \
  --service-discovery static \
  --static-backends "http://backend:8000" \
  --feature-gates "semantic_cache"
```

Cache configuration (optional):

```yaml
semantic_cache:
  enabled: true
  similarity_threshold: 0.95
  ttl: 3600  # Cache TTL in seconds
```

## Health Check Configuration

### Backend Health Checks

```bash
vllm-router \
  --service-discovery static \
  --static-backends "http://backend1:8000,http://backend2:8000" \
  --static-backend-health-checks \
  --health-check-interval 10
```

**Options**:
- `--static-backend-health-checks` - Enable health checking
- `--health-check-interval` - Interval in seconds (default: 10)

### Router Health Endpoint

Access health status:

```bash
curl http://localhost:8001/health
```

Response:

```json
{
  "status": "healthy",
  "backends": {
    "http://backend1:8000": "healthy",
    "http://backend2:8000": "healthy"
  },
  "version": "1.0.0"
}
```

## Logging Configuration

### Log Level

```bash
export LOG_LEVEL=DEBUG  # DEBUG, INFO, WARNING, ERROR
vllm-router --port 8001
```

### Structured Logging

Logs are JSON-formatted by default:

```json
{
  "timestamp": "2026-01-19T10:00:00Z",
  "level": "INFO",
  "message": "Routing request req-123 to http://backend:8000",
  "request_id": "req-123",
  "model": "dall-e-3"
}
```

## OpenTelemetry Tracing

Enable distributed tracing:

```bash
export OTEL_ENABLED=true
export OTEL_EXPORTER_OTLP_ENDPOINT=http://jaeger:4318

vllm-router --port 8001
```

## Performance Tuning

### Connection Pool

Configure aiohttp connection pool:

```yaml
connection_pool:
  max_connections: 100
  max_keepalive_connections: 20
  keepalive_timeout: 30
```

### Request Timeout

```bash
vllm-router \
  --request-timeout 300  # 5 minutes
```

### Worker Processes

```bash
# Run with uvicorn workers
uvicorn vllm_router.app:app \
  --host 0.0.0.0 \
  --port 8001 \
  --workers 4
```

## Security Configuration

### API Key Validation

Router forwards `Authorization` header to backends. Implement key validation in backends or use a gateway:

```yaml
# Example with API Gateway
backend:
  auth:
    type: bearer
    validate_url: http://auth-service/validate
```

### TLS/SSL

```bash
uvicorn vllm_router.app:app \
  --host 0.0.0.0 \
  --port 8001 \
  --ssl-keyfile /path/to/key.pem \
  --ssl-certfile /path/to/cert.pem
```

## Complete Example

### Production Configuration

```bash
vllm-router \
  --service-discovery k8s \
  --k8s-namespace production \
  --k8s-label-selector "app=vllm,tier=backend" \
  --k8s-port 8000 \
  --routing-logic kvaware \
  --host 0.0.0.0 \
  --port 8001 \
  --engine-stats-interval 30 \
  --request-stats-window 60 \
  --log-stats \
  --sentry-dsn "https://your-sentry-dsn"
```

With environment variables:

```bash
export SERVICE_DISCOVERY=k8s
export K8S_NAMESPACE=production
export K8S_LABEL_SELECTOR="app=vllm,tier=backend"
export K8S_PORT=8000
export ROUTING_LOGIC=kvaware
export PORT=8001
export ENGINE_STATS_INTERVAL=30
export LOG_STATS=true
export SENTRY_DSN="https://your-sentry-dsn"

vllm-router
```

## See Also

- **[Deployment Guide](deployment.md)** - Production deployment
- **[API Reference](api/endpoints.md)** - API endpoints
- **[Development Guide](development/implementation.md)** - Architecture details
