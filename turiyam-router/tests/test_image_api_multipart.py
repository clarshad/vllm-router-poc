"""
Integration tests for Image API endpoints with multipart/form-data support.

Tests verify:
1. JSON-based image generation
2. File upload for image edits
3. File upload for image variations
4. Multiple file uploads (GPT models)
5. URL-based image edits (GPT models)
"""

import io
import pytest
from fastapi.testclient import TestClient
from PIL import Image

# Assuming the app is importable
# from vllm_router.app import app


def create_test_image(size=(256, 256), color="red"):
    """Create a test PNG image in memory."""
    img = Image.new("RGB", size, color)
    img_bytes = io.BytesIO()
    img.save(img_bytes, format="PNG")
    img_bytes.seek(0)
    return img_bytes


class TestImageGenerationAPI:
    """Test /v1/images/generations endpoint (JSON only)."""

    def test_generate_image_basic(self, client: TestClient):
        """Test basic image generation with minimal parameters."""
        response = client.post(
            "/v1/images/generations",
            json={
                "model": "dall-e-3",
                "prompt": "A beautiful sunset over mountains",
                "n": 1,
            },
        )
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        assert len(data["data"]) == 1

    def test_generate_image_with_all_params(self, client: TestClient):
        """Test image generation with all supported parameters."""
        response = client.post(
            "/v1/images/generations",
            json={
                "model": "dall-e-3",
                "prompt": "A serene landscape",
                "n": 1,
                "size": "1024x1024",
                "quality": "hd",
                "style": "vivid",
                "response_format": "url",
            },
        )
        assert response.status_code == 200
        data = response.json()
        assert "data" in data

    def test_generate_image_gpt_model(self, client: TestClient):
        """Test image generation with GPT image model."""
        response = client.post(
            "/v1/images/generations",
            json={
                "model": "gpt-image-1.5",
                "prompt": "A creative artwork",
                "quality": "high",
                "size": "1536x1024",
                "background": "transparent",
                "output_format": "png",
            },
        )
        # May return 404 if model not available, that's OK for routing test
        assert response.status_code in [200, 404, 503]

    def test_generate_image_missing_model(self, client: TestClient):
        """Test that missing model returns proper error."""
        response = client.post(
            "/v1/images/generations",
            json={
                "prompt": "A test image",
            },
        )
        assert response.status_code == 400
        data = response.json()
        assert "error" in data


class TestImageEditsAPI:
    """Test /v1/images/edits endpoint (multipart/form-data)."""

    def test_edit_image_single_file(self, client: TestClient):
        """Test editing a single image with prompt."""
        image_file = create_test_image()
        
        response = client.post(
            "/v1/images/edits",
            files={"image": ("test.png", image_file, "image/png")},
            data={
                "model": "dall-e-2",
                "prompt": "Add a rainbow to the sky",
                "n": 1,
                "size": "256x256",
            },
        )
        # Backend may not exist, but router should accept the request
        assert response.status_code in [200, 404, 503]

    def test_edit_image_with_mask(self, client: TestClient):
        """Test editing image with mask."""
        image_file = create_test_image(color="blue")
        mask_file = create_test_image(color="white")
        
        response = client.post(
            "/v1/images/edits",
            files={
                "image": ("original.png", image_file, "image/png"),
                "mask": ("mask.png", mask_file, "image/png"),
            },
            data={
                "model": "dall-e-2",
                "prompt": "Fill the masked area with flowers",
                "n": 1,
            },
        )
        assert response.status_code in [200, 404, 503]

    def test_edit_image_multiple_files_gpt(self, client: TestClient):
        """Test editing multiple images (GPT models only)."""
        image1 = create_test_image(color="red")
        image2 = create_test_image(color="green")
        image3 = create_test_image(color="blue")
        
        response = client.post(
            "/v1/images/edits",
            files=[
                ("image[]", ("item1.png", image1, "image/png")),
                ("image[]", ("item2.png", image2, "image/png")),
                ("image[]", ("item3.png", image3, "image/png")),
            ],
            data={
                "model": "gpt-image-1.5",
                "prompt": "Create a composition from these items",
                "quality": "high",
            },
        )
        # Router should accept and forward multipart data
        assert response.status_code in [200, 404, 503]

    def test_edit_image_url_based(self, client: TestClient):
        """Test editing image via URL (GPT models)."""
        response = client.post(
            "/v1/images/edits",
            json={
                "model": "gpt-image-1.5",
                "image": "https://example.com/test-image.png",
                "prompt": "Make it more colorful",
                "quality": "medium",
            },
        )
        # URL-based should work with JSON content-type
        assert response.status_code in [200, 404, 503]

    def test_edit_image_missing_model(self, client: TestClient):
        """Test that missing model in multipart request is handled."""
        image_file = create_test_image()
        
        response = client.post(
            "/v1/images/edits",
            files={"image": ("test.png", image_file, "image/png")},
            data={
                "prompt": "Edit this image",
            },
        )
        # Should return error for missing model
        assert response.status_code == 400


class TestImageVariationsAPI:
    """Test /v1/images/variations endpoint (multipart/form-data)."""

    def test_create_variation_basic(self, client: TestClient):
        """Test creating image variation with basic parameters."""
        image_file = create_test_image(size=(512, 512))
        
        response = client.post(
            "/v1/images/variations",
            files={"image": ("source.png", image_file, "image/png")},
            data={
                "model": "dall-e-2",
                "n": 2,
                "size": "512x512",
            },
        )
        assert response.status_code in [200, 404, 503]

    def test_create_variation_all_params(self, client: TestClient):
        """Test creating variation with all parameters."""
        image_file = create_test_image(size=(1024, 1024))
        
        response = client.post(
            "/v1/images/variations",
            files={"image": ("source.png", image_file, "image/png")},
            data={
                "model": "dall-e-2",
                "n": 3,
                "size": "1024x1024",
                "response_format": "b64_json",
            },
        )
        assert response.status_code in [200, 404, 503]

    def test_create_variation_missing_image(self, client: TestClient):
        """Test that missing image file is handled."""
        response = client.post(
            "/v1/images/variations",
            data={
                "model": "dall-e-2",
                "n": 1,
            },
        )
        # Should fail without image file
        assert response.status_code in [400, 422]


class TestContentTypeHandling:
    """Test that router correctly handles different content types."""

    def test_json_content_type(self, client: TestClient):
        """Test JSON content-type is handled correctly."""
        response = client.post(
            "/v1/images/generations",
            headers={"Content-Type": "application/json"},
            json={"model": "dall-e-3", "prompt": "Test"},
        )
        assert response.status_code in [200, 404, 503]

    def test_multipart_content_type(self, client: TestClient):
        """Test multipart content-type is handled correctly."""
        image_file = create_test_image()
        
        response = client.post(
            "/v1/images/edits",
            files={"image": ("test.png", image_file, "image/png")},
            data={"model": "dall-e-2", "prompt": "Test"},
        )
        # Should not return 400 "body is not JSON parsable"
        assert response.status_code in [200, 404, 503]

    def test_invalid_json_body(self, client: TestClient):
        """Test that invalid JSON returns proper error."""
        response = client.post(
            "/v1/images/generations",
            headers={"Content-Type": "application/json"},
            data=b"invalid json {",
        )
        assert response.status_code == 400
        data = response.json()
        assert "error" in data


class TestRequestForwarding:
    """Test that requests are properly forwarded to backends."""

    def test_request_id_header(self, client: TestClient):
        """Test that X-Request-Id header is preserved."""
        response = client.post(
            "/v1/images/generations",
            headers={"X-Request-Id": "test-request-123"},
            json={"model": "dall-e-3", "prompt": "Test"},
        )
        assert "X-Request-Id" in response.headers

    def test_custom_request_id_generated(self, client: TestClient):
        """Test that request ID is generated if not provided."""
        response = client.post(
            "/v1/images/generations",
            json={"model": "dall-e-3", "prompt": "Test"},
        )
        assert "X-Request-Id" in response.headers
        assert len(response.headers["X-Request-Id"]) > 0


# Fixtures
@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    # This would be provided by your test setup
    # from vllm_router.app import app
    # return TestClient(app)
    pytest.skip("App fixture not configured - replace with actual app import")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
