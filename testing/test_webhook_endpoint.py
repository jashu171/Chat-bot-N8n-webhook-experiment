#!/usr/bin/env python3
"""
Test script for the webhook API endpoint
"""

import requests
import json
import time
import threading
import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(__file__))

from app import app


def start_test_server():
    """Start Flask app in a separate thread for testing"""
    app.run(debug=False, port=5001, host="127.0.0.1", use_reloader=False)


def test_webhook_endpoint():
    """Test the webhook endpoint"""
    base_url = "http://127.0.0.1:5001"

    # Wait for server to start
    time.sleep(2)

    print("Testing webhook API endpoint...")

    # Test 1: Valid GET request
    print("\n1. Testing valid GET request...")
    payload = {"webhook_url": "https://httpbin.org/get", "method": "GET"}

    try:
        response = requests.post(f"{base_url}/api/webhook", json=payload, timeout=10)
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Response Status: {result['status']}")
        if result["status"] == "success":
            print("✅ GET request test passed")
        else:
            print(f"❌ GET request test failed: {result.get('error', 'Unknown error')}")
    except Exception as e:
        print(f"❌ GET request test failed with exception: {e}")

    # Test 2: Valid POST request
    print("\n2. Testing valid POST request...")
    payload = {
        "webhook_url": "https://httpbin.org/post",
        "method": "POST",
        "data": {"test": "data", "message": "Hello from webhook test"},
    }

    try:
        response = requests.post(f"{base_url}/api/webhook", json=payload, timeout=10)
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Response Status: {result['status']}")
        if result["status"] == "success":
            print("✅ POST request test passed")
        else:
            print(
                f"❌ POST request test failed: {result.get('error', 'Unknown error')}"
            )
    except Exception as e:
        print(f"❌ POST request test failed with exception: {e}")

    # Test 3: Invalid URL
    print("\n3. Testing invalid URL...")
    payload = {"webhook_url": "invalid-url", "method": "GET"}

    try:
        response = requests.post(f"{base_url}/api/webhook", json=payload, timeout=10)
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Response Status: {result['status']}")
        if result["status"] == "error" and result.get("error_code") == "INVALID_URL":
            print("✅ Invalid URL test passed")
        else:
            print(f"❌ Invalid URL test failed: Expected error with INVALID_URL code")
    except Exception as e:
        print(f"❌ Invalid URL test failed with exception: {e}")

    # Test 4: Missing webhook_url
    print("\n4. Testing missing webhook_url...")
    payload = {"method": "GET"}

    try:
        response = requests.post(f"{base_url}/api/webhook", json=payload, timeout=10)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 400:
            result = response.json()
            print(f"Response Status: {result['status']}")
            if result["status"] == "error" and "webhook_url" in result["error"]:
                print("✅ Missing webhook_url test passed")
            else:
                print(f"❌ Missing webhook_url test failed: {result}")
        else:
            print(f"❌ Missing webhook_url test failed: Expected 400 status code")
    except Exception as e:
        print(f"❌ Missing webhook_url test failed with exception: {e}")

    # Test 5: Invalid method
    print("\n5. Testing invalid method...")
    payload = {"webhook_url": "https://httpbin.org/get", "method": "DELETE"}

    try:
        response = requests.post(f"{base_url}/api/webhook", json=payload, timeout=10)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 400:
            result = response.json()
            print(f"Response Status: {result['status']}")
            if result["status"] == "error" and "method" in result["error"]:
                print("✅ Invalid method test passed")
            else:
                print(f"❌ Invalid method test failed: {result}")
        else:
            print(f"❌ Invalid method test failed: Expected 400 status code")
    except Exception as e:
        print(f"❌ Invalid method test failed with exception: {e}")

    print("\n🎉 Webhook endpoint tests completed!")


if __name__ == "__main__":
    # Start Flask server in background thread
    server_thread = threading.Thread(target=start_test_server, daemon=True)
    server_thread.start()

    # Run tests
    test_webhook_endpoint()
