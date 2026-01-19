#!/usr/bin/env python3
"""
Test script for Turiyam Router Image API endpoints.

This script tests the three image API endpoints:
1. POST /v1/images/generations
2. POST /v1/images/edits
3. POST /v1/images/variations
"""

import requests
import json
from pathlib import Path


def test_image_generation(base_url="http://localhost:8001"):
    """Test image generation endpoint."""
    print("\n=== Testing Image Generation ===")
    
    url = f"{base_url}/v1/images/generations"
    payload = {
        "model": "dall-e-3",
        "prompt": "A serene mountain landscape at sunset",
        "n": 1,
        "size": "1024x1024",
        "quality": "hd"
    }
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False


def test_image_edit(base_url="http://localhost:8001", image_path=None):
    """Test image edit endpoint."""
    print("\n=== Testing Image Edit ===")
    
    url = f"{base_url}/v1/images/edits"
    
    # If no image provided, just test the endpoint is available
    if not image_path or not Path(image_path).exists():
        print("No valid image file provided, testing endpoint availability only")
        try:
            # Send an empty request to check if endpoint exists
            response = requests.post(url, data={}, timeout=10)
            print(f"Status Code: {response.status_code}")
            # 400 is expected for missing required fields, which means endpoint exists
            return response.status_code in [400, 422]
        except Exception as e:
            print(f"Error: {e}")
            return False
    
    # If image provided, send full request
    files = {
        'image': open(image_path, 'rb')
    }
    data = {
        'prompt': 'Add a rainbow in the sky',
        'n': 1,
        'size': '1024x1024'
    }
    
    try:
        response = requests.post(url, files=files, data=data, timeout=30)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False


def test_image_variation(base_url="http://localhost:8001", image_path=None):
    """Test image variation endpoint."""
    print("\n=== Testing Image Variation ===")
    
    url = f"{base_url}/v1/images/variations"
    
    # If no image provided, just test the endpoint is available
    if not image_path or not Path(image_path).exists():
        print("No valid image file provided, testing endpoint availability only")
        try:
            # Send an empty request to check if endpoint exists
            response = requests.post(url, data={}, timeout=10)
            print(f"Status Code: {response.status_code}")
            # 400 is expected for missing required fields, which means endpoint exists
            return response.status_code in [400, 422]
        except Exception as e:
            print(f"Error: {e}")
            return False
    
    # If image provided, send full request
    files = {
        'image': open(image_path, 'rb')
    }
    data = {
        'n': 2,
        'size': '1024x1024'
    }
    
    try:
        response = requests.post(url, files=files, data=data, timeout=30)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False


def test_health_check(base_url="http://localhost:8001"):
    """Test router health endpoint."""
    print("\n=== Testing Health Check ===")
    
    url = f"{base_url}/health"
    
    try:
        response = requests.get(url, timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("Turiyam Router - Image API Test Suite")
    print("=" * 60)
    
    base_url = "http://localhost:8001"
    
    results = {
        "Health Check": test_health_check(base_url),
        "Image Generation": test_image_generation(base_url),
        "Image Edit": test_image_edit(base_url),
        "Image Variation": test_image_variation(base_url),
    }
    
    print("\n" + "=" * 60)
    print("Test Results Summary")
    print("=" * 60)
    
    for test_name, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name:.<40} {status}")
    
    print("=" * 60)
    
    all_passed = all(results.values())
    if all_passed:
        print("\n🎉 All tests passed!")
    else:
        print("\n⚠️  Some tests failed. Check the output above for details.")
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
