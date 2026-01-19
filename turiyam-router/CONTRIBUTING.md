# Contributing to Turiyam Router

Thank you for your interest in contributing! This guide will help you get started.

## 🚀 Quick Start for Contributors

1. **Fork and Clone**
   ```bash
   git clone https://github.com/your-username/turiyam-router.git
   cd turiyam-router
   ```

2. **Set up Development Environment**
   ```bash
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # or `venv\Scripts\activate` on Windows
   
   # Install in development mode with all extras
   pip install -e .[test,semantic_cache]
   ```

3. **Make Your Changes**
   ```bash
   # Create a feature branch
   git checkout -b feature/your-feature-name
   
   # Make changes
   # ...
   
   # Run tests
   pytest
   ```

4. **Submit Pull Request**
   ```bash
   git add .
   git commit -m "Description of your changes"
   git push origin feature/your-feature-name
   ```

## 📋 Development Guidelines

### Code Style

We follow PEP 8 and use automated formatting:

```bash
# Format code
black vllm_router/
isort vllm_router/

# Check style
flake8 vllm_router/
mypy vllm_router/
```

### Testing

All contributions must include tests:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=vllm_router --cov-report=html

# Test specific module
pytest tests/test_image_api_multipart.py -v
```

### Documentation

Update documentation for any user-facing changes:

- **API changes**: Update `docs/api/` 
- **Configuration changes**: Update `docs/configuration.md`
- **New features**: Update `README.md` and relevant guides
- **Code changes**: Update docstrings and comments

## 🎯 What to Contribute

### Good First Issues

Look for issues labeled `good-first-issue`:
- Documentation improvements
- Test coverage additions
- Bug fixes
- Example code

### Priority Areas

- **Image API enhancements** - Additional model support
- **Routing improvements** - New routing strategies
- **Performance optimizations** - Caching, connection pooling
- **Testing** - Integration tests, load tests
- **Documentation** - Tutorials, examples, guides

## 🔧 Adding New Features

### Adding New API Endpoints

1. **Create router file** in `routers/`:
   ```python
   # routers/new_feature_router.py
   from fastapi import APIRouter, Request, BackgroundTasks
   
   new_feature_router = APIRouter()
   
   @new_feature_router.post("/v1/new/endpoint")
   async def route_new_endpoint(request: Request, background_tasks: BackgroundTasks):
       return await route_general_request(request, "/v1/new/endpoint", background_tasks)
   ```

2. **Register router** in `app.py`:
   ```python
   from vllm_router.routers.new_feature_router import new_feature_router
   app.include_router(new_feature_router)
   ```

3. **Add tests** in `tests/`:
   ```python
   # tests/test_new_feature.py
   def test_new_endpoint(client):
       response = client.post("/v1/new/endpoint", json={...})
       assert response.status_code == 200
   ```

4. **Update documentation**:
   - Add to `docs/api/endpoints.md`
   - Update `README.md` if user-facing
   - Add usage examples

### Adding New Routing Strategies

1. **Create router class** in `routers/routing_logic.py`:
   ```python
   class NewRouter(BaseRouter):
       def route_request(self, endpoints, engine_stats, request_stats, request):
           # Your routing logic
           return selected_backend_url
   ```

2. **Register in CLI** (`__main__.py`)

3. **Add tests** for routing behavior

4. **Document** in `docs/configuration.md`

## 🧪 Testing Guidelines

### Test Structure

```python
import pytest
from fastapi.testclient import TestClient

class TestNewFeature:
    """Test suite for new feature."""
    
    def test_basic_functionality(self, client: TestClient):
        """Test basic case."""
        response = client.post("/v1/endpoint", json={...})
        assert response.status_code == 200
    
    def test_error_handling(self, client: TestClient):
        """Test error cases."""
        response = client.post("/v1/endpoint", json={})
        assert response.status_code == 400
    
    @pytest.mark.integration
    def test_with_backend(self, client: TestClient):
        """Integration test with real backend."""
        # Requires backend running
        pass
```

### Test Coverage

Aim for:
- **New features**: 100% coverage
- **Bug fixes**: Test for the bug
- **Refactoring**: Maintain or improve coverage

## 📝 Documentation Guidelines

### Writing Documentation

- **Clear and concise** - Get to the point
- **Examples** - Show, don't just tell
- **Complete** - Cover all parameters and options
- **Accurate** - Test all code examples

### Documentation Structure

```
docs/
├── README.md              # Documentation index
├── quickstart.md          # Getting started
├── deployment.md          # Production deployment
├── configuration.md       # Configuration reference
├── api/
│   ├── endpoints.md       # All endpoints
│   └── image-api.md       # Image API details
└── development/
    ├── implementation.md  # Architecture
    ├── multipart.md       # Technical details
    ├── status.md          # Current status
    └── testing.md         # Testing guide
```

### Code Documentation

```python
def route_general_request(
    request: Request, 
    endpoint: str, 
    background_tasks: BackgroundTasks
):
    """
    Route incoming request to backend server.
    
    Handles both JSON and multipart/form-data requests. Extracts model
    from request, discovers backends, applies routing logic, and forwards
    request to selected backend.
    
    Args:
        request: The incoming HTTP request
        endpoint: Target endpoint path (e.g., "/v1/images/generations")
        background_tasks: FastAPI background tasks manager
        
    Returns:
        StreamingResponse with backend response data
        
    Raises:
        HTTPException: If model not found or invalid request
    """
```

## 🔍 Code Review Process

### Before Submitting PR

- [ ] All tests pass (`pytest`)
- [ ] Code is formatted (`black`, `isort`)
- [ ] Documentation updated
- [ ] No linting errors (`flake8`)
- [ ] Type hints added (`mypy`)
- [ ] Commit messages are clear

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation
- [ ] Refactoring

## Testing
How was this tested?

## Checklist
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] Code formatted
- [ ] No breaking changes (or documented)
```

## 🐛 Reporting Bugs

### Bug Report Template

```markdown
**Describe the bug**
Clear description of the issue

**To Reproduce**
Steps to reproduce:
1. Start router with '...'
2. Send request '...'
3. See error

**Expected behavior**
What should happen

**Actual behavior**
What actually happens

**Environment**
- OS: [e.g., Ubuntu 22.04]
- Python version: [e.g., 3.10]
- Router version: [e.g., 1.0.0]

**Logs**
```
Relevant log output
```
```

## 💡 Feature Requests

We welcome feature requests! Please:

1. **Search existing issues** first
2. **Describe the use case** clearly
3. **Explain the benefit** to users
4. **Consider implementation** if possible

## 📄 License

By contributing, you agree that your contributions will be licensed under Apache License 2.0.

## 🙏 Thank You!

Every contribution helps make Turiyam Router better. Thank you for taking the time to contribute!

## 📞 Questions?

- **GitHub Discussions** - For questions and discussions
- **GitHub Issues** - For bugs and features
- **Documentation** - Check `docs/` first

---

**[← Back to README](README.md)** • **[Development Guide](docs/development/implementation.md)** • **[Testing Guide](docs/development/testing.md)**
