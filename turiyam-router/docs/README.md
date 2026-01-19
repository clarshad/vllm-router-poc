# Turiyam Router Documentation

Complete documentation for Turiyam Router - an enhanced OpenAI-compatible router with full Image API support.

> **Note**: Turiyam Router is built from [vllm_router](https://github.com/vllm-project/production-stack/tree/main/src/vllm_router) and extends it with complete OpenAI Image API implementation.

## 📚 Documentation Index

### Getting Started
- **[Quick Start Guide](quickstart.md)** - Get up and running in 5 minutes
- **[Deployment Guide](deployment.md)** - Docker, Kubernetes, and production deployment
- **[Configuration Guide](configuration.md)** - Complete configuration reference

### API Reference
- **[Image API Reference](api/image-api.md)** - Detailed Image API documentation
- **[All Supported Endpoints](api/endpoints.md)** - Complete endpoint reference

### Development
- **[Implementation Guide](development/implementation.md)** - Architecture and design
- **[Multipart Support](development/multipart.md)** - File upload implementation details
- **[Testing Guide](development/testing.md)** - Running and writing tests
- **[Implementation Status](development/status.md)** - Current features and compliance

## 🎯 Quick Links

### For Users
- [Installation & Setup](quickstart.md#installation)
- [Usage Examples](../README.md#usage-examples)
- [Deployment Options](deployment.md)
- [Configuration Options](configuration.md)

### For Developers
- [Architecture Overview](development/implementation.md#architecture)
- [Adding New Endpoints](development/implementation.md#extending)
- [Testing Your Changes](development/testing.md)
- [Contribution Guidelines](../CONTRIBUTING.md)

### For Operators
- [Docker Deployment](deployment.md#docker-deployment)
- [Kubernetes Deployment](deployment.md#kubernetes-deployment)
- [Monitoring & Metrics](deployment.md#monitoring)
- [Troubleshooting](deployment.md#troubleshooting)

## 📖 Documentation by Topic

### Image API
- [Image Generation](api/image-api.md#image-generation) - Generate images from prompts
- [Image Editing](api/image-api.md#image-edits) - Edit images with prompts
- [Image Variations](api/image-api.md#image-variations) - Create image variations
- [File Upload Guide](development/multipart.md) - Multipart/form-data handling

### Routing & Load Balancing
- [Routing Strategies](configuration.md#routing-logic) - Round-robin, session, KV-aware
- [Service Discovery](configuration.md#service-discovery) - Kubernetes & static
- [Backend Configuration](deployment.md#backend-setup)

### Observability
- [Metrics & Monitoring](deployment.md#monitoring) - Prometheus integration
- [Health Checks](deployment.md#health-checks) - Endpoint monitoring
- [Request Tracing](development/implementation.md#tracing) - OpenTelemetry support

### Security
- [Authentication](configuration.md#security-configuration) - API key handling
- [TLS/SSL](configuration.md#tlsssl) - Secure connections
- [Best Practices](deployment.md#production-best-practices)

## 🔍 Search Documentation

### By Feature
- **Image API**: [Image API Ref](api/image-api.md), [Multipart](development/multipart.md)
- **Chat API**: [Endpoints](api/endpoints.md#chat--completions)
- **Embeddings**: [Endpoints](api/endpoints.md#embeddings)
- **Batches**: [Endpoints](api/endpoints.md#batch-processing)
- **Files**: [Endpoints](api/endpoints.md#files-management)

### By Use Case
- **Getting Started**: [Quick Start](quickstart.md)
- **Production Deployment**: [Deployment](deployment.md), [Configuration](configuration.md)
- **Development**: [Implementation](development/implementation.md), [Testing](development/testing.md)
- **Troubleshooting**: [Deployment Guide](deployment.md#troubleshooting)

### By Technology
- **Docker**: [Docker Deployment](deployment.md#docker-deployment)
- **Kubernetes**: [K8s Deployment](deployment.md#kubernetes-deployment)
- **Python**: [Quick Start](quickstart.md), [Testing](development/testing.md)
- **OpenAI SDK**: [Usage Examples](../README.md#usage-examples)

## 📝 Document Updates

This documentation is actively maintained. Last updated: January 2026.

### Recent Changes
- ✅ Complete Image API implementation
- ✅ Multipart/form-data support
- ✅ Docker & Kubernetes deployment
- ✅ Comprehensive testing guide

### Upcoming
- [ ] Helm chart deployment
- [ ] Advanced routing examples
- [ ] Performance tuning guide
- [ ] Migration guides

## 🤝 Contributing to Docs

Found an issue or want to improve the documentation?

1. Check existing documentation for similar topics
2. Follow the [documentation style guide](development/style-guide.md)
3. Submit a pull request with your changes

## 📞 Getting Help

- **Documentation Issues**: Open an issue on GitHub
- **Feature Requests**: GitHub Discussions
- **Bug Reports**: GitHub Issues
- **General Questions**: GitHub Discussions

## 📄 License

This documentation is licensed under Apache License 2.0, same as the project.

---

**[← Back to Main README](../README.md)**
