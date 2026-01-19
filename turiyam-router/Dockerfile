FROM python:3.12-slim

LABEL maintainer="Turiyam AI"
LABEL description="Turiyam Router - OpenAI-compatible router with image API support"

WORKDIR /app

# Install system dependencies
RUN --mount=type=cache,target=/var/lib/apt --mount=type=cache,target=/var/cache/apt \
    apt-get update && \
    apt-get install -y --no-install-recommends \
        git \
        curl \
        ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# Copy application files
COPY . /app/

# Install Python dependencies
ARG INSTALL_OPTIONAL_DEP=semantic_cache
ENV INSTALL_OPTIONAL_DEP=${INSTALL_OPTIONAL_DEP}

RUN pip install --no-cache-dir uv && \
    uv venv /opt/venv && \
    . /opt/venv/bin/activate && \
    uv pip install --upgrade --no-cache-dir pip setuptools && \
    if [ -f requirements.txt ]; then \
        uv pip install --no-cache-dir -r requirements.txt; \
    fi && \
    uv pip install --no-cache-dir fastapi uvicorn aiohttp kubernetes

# Set environment variables
ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONUNBUFFERED=1

# Expose ports
EXPOSE 8001 29000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8001/health || exit 1

# Set the entrypoint to Python module
ENTRYPOINT ["/opt/venv/bin/python", "-m", "uvicorn"]
CMD ["vllm_router.app:app", "--host", "0.0.0.0", "--port", "8001"]
