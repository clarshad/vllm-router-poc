# Docker & Kubernetes Deployment Guide

This guide covers deploying Turiyam Router as a Docker container and on Kubernetes clusters.

## Table of Contents
- [Docker Deployment](#docker-deployment)
- [Kubernetes Deployment](#kubernetes-deployment)
- [Configuration](#configuration)
- [Monitoring](#monitoring)

---

## Docker Deployment

### Quick Start with Docker

#### 1. Build the Docker Image

```bash
cd /Users/ini8labs/projects/turiyam_ai/turiyam-router

# Build with default options
docker build -t turiyam-router:latest .

# Build with semantic cache support
docker build \
  --build-arg INSTALL_OPTIONAL_DEP=semantic_cache \
  -t turiyam-router:latest .
```

#### 2. Run the Container

**With Static Backends:**
```bash
docker run -d \
  --name turiyam-router \
  -p 8001:8001 \
  -p 29000:29000 \
  -e SERVICE_DISCOVERY=static \
  -e STATIC_BACKENDS="http://backend1:8000,http://backend2:8000" \
  -e STATIC_MODELS="dall-e-3,gpt-4" \
  -e STATIC_MODEL_TYPES="image,chat" \
  -e ROUTING_LOGIC=roundrobin \
  turiyam-router:latest
```

**Interactive Mode (for testing):**
```bash
docker run -it --rm \
  --name turiyam-router \
  -p 8001:8001 \
  turiyam-router:latest \
  --help
```

#### 3. Using Docker Compose

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f turiyam-router

# Stop services
docker-compose down

# Rebuild and restart
docker-compose up -d --build
```

**Edit docker-compose.yml to configure your backends:**
```yaml
services:
  turiyam-router:
    environment:
      - STATIC_BACKENDS=http://your-backend:8000
      - STATIC_MODELS=your-model-name
```

### Docker Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `SERVICE_DISCOVERY` | `static` | `static` or `k8s` |
| `STATIC_BACKENDS` | - | Comma-separated backend URLs |
| `STATIC_MODELS` | - | Comma-separated model names |
| `STATIC_MODEL_TYPES` | - | Model types (image, chat, etc.) |
| `ROUTING_LOGIC` | `roundrobin` | Routing algorithm |
| `HOST` | `0.0.0.0` | Server bind address |
| `PORT` | `8001` | Server port |
| `ENGINE_STATS_INTERVAL` | `30` | Stats interval (seconds) |
| `LOG_STATS` | `false` | Enable stats logging |

### Docker Health Check

The container includes automatic health checks:
```bash
# Check container health
docker ps

# Manual health check
curl http://localhost:8001/health
```

### Docker Networking

**Bridge Network (default):**
```bash
docker network create turiyam-network

docker run -d \
  --name turiyam-router \
  --network turiyam-network \
  -p 8001:8001 \
  turiyam-router:latest
```

**Host Network:**
```bash
docker run -d \
  --name turiyam-router \
  --network host \
  turiyam-router:latest
```

---

## Kubernetes Deployment

### Prerequisites

- Kubernetes cluster (v1.20+)
- `kubectl` configured
- Docker registry access (or local images)

### Deployment Options

We provide two K8s deployment configurations:

1. **k8s-deployment.yaml** - Dynamic service discovery
2. **k8s-static-deployment.yaml** - Static backends

### Option 1: Dynamic Service Discovery

This mode discovers backend pods automatically via Kubernetes API.

#### 1. Build and Push Image

```bash
# Build the image
docker build -t turiyam-router:latest .

# Tag for your registry
docker tag turiyam-router:latest your-registry/turiyam-router:latest

# Push to registry
docker push your-registry/turiyam-router:latest
```

For local testing with kind/minikube:
```bash
# Load image into kind
kind load docker-image turiyam-router:latest

# Or for minikube
minikube image load turiyam-router:latest
```

#### 2. Deploy to Kubernetes

```bash
# Apply the deployment
kubectl apply -f k8s-deployment.yaml

# Check status
kubectl get pods -l app=turiyam-router
kubectl get svc turiyam-router

# View logs
kubectl logs -f deployment/turiyam-router
```

#### 3. Configure Backend Discovery

The router will discover pods with label `app=image-backend`:

```yaml
# Your backend deployment should have this label
apiVersion: apps/v1
kind: Deployment
metadata:
  name: image-backend
spec:
  template:
    metadata:
      labels:
        app: image-backend  # Router will discover this
```

Edit the ConfigMap to change discovery settings:
```bash
kubectl edit configmap turiyam-router-config
```

### Option 2: Static Backends

For fixed backend URLs.

#### 1. Configure Static Backends

Edit `k8s-static-deployment.yaml`:
```yaml
data:
  STATIC_BACKENDS: "http://backend1:8000,http://backend2:8000"
  STATIC_MODELS: "dall-e-3,gpt-image-1"
  STATIC_MODEL_TYPES: "image,image"
```

#### 2. Deploy

```bash
kubectl apply -f k8s-static-deployment.yaml

# Check status
kubectl get pods -l app=turiyam-router-static
kubectl get svc turiyam-router-static
```

### Access the Router

**Via LoadBalancer:**
```bash
# Get external IP
kubectl get svc turiyam-router

# Test
EXTERNAL_IP=$(kubectl get svc turiyam-router -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
curl http://$EXTERNAL_IP/health
```

**Via Port Forward (for testing):**
```bash
kubectl port-forward svc/turiyam-router 8001:80

# Test locally
curl http://localhost:8001/health
```

**Via Ingress:**
```bash
# Apply ingress
kubectl apply -f k8s-static-deployment.yaml

# Check ingress
kubectl get ingress turiyam-router-ingress

# Access via hostname
curl http://turiyam-router.example.com/health
```

### Scaling

```bash
# Scale up
kubectl scale deployment turiyam-router --replicas=5

# Auto-scaling (HPA)
kubectl autoscale deployment turiyam-router \
  --cpu-percent=70 \
  --min=2 \
  --max=10
```

### Update Deployment

```bash
# Update image
kubectl set image deployment/turiyam-router \
  router=turiyam-router:v2.0

# Rolling update
kubectl rollout status deployment/turiyam-router

# Rollback if needed
kubectl rollout undo deployment/turiyam-router
```

---

## Configuration

### ConfigMap Updates

Update configuration without redeploying:

```bash
# Edit ConfigMap
kubectl edit configmap turiyam-router-config

# Restart pods to pick up changes
kubectl rollout restart deployment/turiyam-router
```

### Secrets for API Keys

If your backends require authentication:

```bash
# Create secret
kubectl create secret generic router-secrets \
  --from-literal=api-key=your-api-key

# Use in deployment
kubectl edit deployment turiyam-router
```

Add to deployment:
```yaml
env:
- name: API_KEY
  valueFrom:
    secretKeyRef:
      name: router-secrets
      key: api-key
```

### Resource Limits

Adjust based on your workload:

```yaml
resources:
  requests:
    memory: "512Mi"
    cpu: "500m"
  limits:
    memory: "2Gi"
    cpu: "2000m"
```

---

## Monitoring

### Prometheus Metrics

The router exposes metrics on port 29000:

**Docker:**
```bash
curl http://localhost:29000/metrics
```

**Kubernetes:**
```bash
kubectl port-forward svc/turiyam-router 29000:29000
curl http://localhost:29000/metrics
```

### ServiceMonitor for Prometheus Operator

```yaml
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: turiyam-router
  namespace: default
spec:
  selector:
    matchLabels:
      app: turiyam-router
  endpoints:
  - port: metrics
    interval: 30s
    path: /metrics
```

### Health Checks

**Liveness & Readiness:**
```bash
# Check pod health
kubectl describe pod <pod-name>

# Manual health check
kubectl exec -it <pod-name> -- curl localhost:8001/health
```

### Logs

**Docker:**
```bash
docker logs -f turiyam-router
```

**Kubernetes:**
```bash
# Follow logs
kubectl logs -f deployment/turiyam-router

# All pods
kubectl logs -l app=turiyam-router --all-containers=true

# Previous container (after crash)
kubectl logs <pod-name> --previous
```

---

## Troubleshooting

### Docker Issues

**Container won't start:**
```bash
# Check logs
docker logs turiyam-router

# Inspect container
docker inspect turiyam-router

# Check if port is in use
lsof -i :8001
```

**Network connectivity:**
```bash
# Test from container
docker exec -it turiyam-router curl http://backend:8000/health

# Check networks
docker network ls
docker network inspect turiyam-network
```

### Kubernetes Issues

**Pods not starting:**
```bash
# Describe pod
kubectl describe pod <pod-name>

# Check events
kubectl get events --sort-by='.lastTimestamp'

# Check image pull
kubectl get pods -o jsonpath='{.items[*].status.containerStatuses[*].state}'
```

**Service discovery not working:**
```bash
# Check RBAC permissions
kubectl auth can-i list pods --as=system:serviceaccount:default:turiyam-router-sa

# Verify service account
kubectl get serviceaccount turiyam-router-sa
kubectl describe clusterrolebinding turiyam-router-binding
```

**Backend connection issues:**
```bash
# Test from router pod
kubectl exec -it <router-pod> -- curl http://backend:8000/health

# Check DNS
kubectl exec -it <router-pod> -- nslookup backend

# Check network policies
kubectl get networkpolicies
```

---

## Production Best Practices

### Security

1. **Use non-root user:**
```dockerfile
# Add to Dockerfile
USER 1000:1000
```

2. **Read-only filesystem:**
```yaml
securityContext:
  readOnlyRootFilesystem: true
```

3. **Network policies:**
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: turiyam-router-netpol
spec:
  podSelector:
    matchLabels:
      app: turiyam-router
  policyTypes:
  - Ingress
  - Egress
```

### High Availability

1. **Multiple replicas:** At least 2-3 replicas
2. **Pod anti-affinity:** Spread across nodes
3. **PodDisruptionBudget:**
```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: turiyam-router-pdb
spec:
  minAvailable: 1
  selector:
    matchLabels:
      app: turiyam-router
```

### Performance Tuning

1. **Resource requests/limits:** Set appropriately
2. **Connection pooling:** Configure in backends
3. **Horizontal scaling:** Use HPA

---

## Examples

### Full Stack Deployment

See [examples/full-stack/](examples/full-stack/) for complete examples including:
- Router + DALL-E backend
- Router + Multiple models
- Router with Ingress + TLS

### CI/CD Integration

Example GitHub Actions workflow:
```yaml
name: Deploy Turiyam Router

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Build image
        run: docker build -t turiyam-router:${{ github.sha }} .
      
      - name: Push to registry
        run: docker push turiyam-router:${{ github.sha }}
      
      - name: Deploy to K8s
        run: |
          kubectl set image deployment/turiyam-router \
            router=turiyam-router:${{ github.sha }}
```

---

## Support

For issues and questions:
- Check logs first
- Review [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- Open an issue on GitHub
