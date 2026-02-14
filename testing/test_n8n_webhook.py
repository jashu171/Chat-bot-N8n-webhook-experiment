#!/usr/bin/env python3
"""
Test script for N8N webhook integration
This script tests the webhook functionality without requiring a browser
"""

import requests
import json
import time
import sys
from datetime import datetime

def test_webhook_endpoint():
    """Test the Flask webhook endpoint"""
    print("🧪 Testing N8N Webhook Integration")
    print("=" * 50)
    
    # Test data
    webhook_url = "http://localhost:5678/webhook-test/chicago"
    flask_endpoint = "http://localhost:4000/api/webhook"
    
    # Test 1: GET Request
    print("\n1️⃣ Testing GET Request")
    print(f"   Webhook URL: {webhook_url}")
    
    get_payload = {
        "webhook_url": webhook_url,
        "method": "GET"
    }
    
    try:
        response = requests.post(
            flask_endpoint,
            json=get_payload,
            timeout=30
        )
        
        print(f"   Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Success: {data.get('message', 'No message')}")
            print(f"   Processing Time: {data.get('processing_time', 'N/A')}s")
            if data.get('data'):
                print(f"   Response Data: {json.dumps(data['data'], indent=2)[:200]}...")
        else:
            data = response.json()
            print(f"   ❌ Error: {data.get('error', 'Unknown error')}")
            if data.get('error_code'):
                print(f"   Error Code: {data['error_code']}")
                
    except requests.exceptions.ConnectionError:
        print("   ❌ Connection Error: Flask app not running on port 4000")
    except requests.exceptions.Timeout:
        print("   ❌ Timeout: Request took longer than 30 seconds")
    except Exception as e:
        print(f"   ❌ Unexpected Error: {str(e)}")
    
    # Test 2: POST Request with Data
    print("\n2️⃣ Testing POST Request with Data")
    
    post_payload = {
        "webhook_url": webhook_url,
        "method": "POST",
        "data": {
            "test_message": "Hello from Python test script!",
            "timestamp": datetime.now().isoformat(),
            "test_data": {
                "user_id": "test_user_123",
                "action": "webhook_test",
                "parameters": ["param1", "param2", "param3"]
            }
        }
    }
    
    try:
        response = requests.post(
            flask_endpoint,
            json=post_payload,
            timeout=30
        )
        
        print(f"   Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Success: {data.get('message', 'No message')}")
            print(f"   Processing Time: {data.get('processing_time', 'N/A')}s")
            if data.get('data'):
                print(f"   Response Data: {json.dumps(data['data'], indent=2)[:200]}...")
        else:
            data = response.json()
            print(f"   ❌ Error: {data.get('error', 'Unknown error')}")
            if data.get('error_code'):
                print(f"   Error Code: {data['error_code']}")
                
    except requests.exceptions.ConnectionError:
        print("   ❌ Connection Error: Flask app not running on port 4000")
    except requests.exceptions.Timeout:
        print("   ❌ Timeout: Request took longer than 30 seconds")
    except Exception as e:
        print(f"   ❌ Unexpected Error: {str(e)}")
    
    # Test 3: Invalid URL
    print("\n3️⃣ Testing Invalid URL Handling")
    
    invalid_payload = {
        "webhook_url": "invalid-url",
        "method": "GET"
    }
    
    try:
        response = requests.post(
            flask_endpoint,
            json=invalid_payload,
            timeout=30
        )
        
        print(f"   Status Code: {response.status_code}")
        data = response.json()
        print(f"   Expected Error: {data.get('error', 'No error message')}")
        print(f"   Error Code: {data.get('error_code', 'No error code')}")
        
    except Exception as e:
        print(f"   ❌ Unexpected Error: {str(e)}")
    
    # Test 4: Missing webhook_url
    print("\n4️⃣ Testing Missing webhook_url Parameter")
    
    missing_url_payload = {
        "method": "GET"
    }
    
    try:
        response = requests.post(
            flask_endpoint,
            json=missing_url_payload,
            timeout=30
        )
        
        print(f"   Status Code: {response.status_code}")
        data = response.json()
        print(f"   Expected Error: {data.get('error', 'No error message')}")
        
    except Exception as e:
        print(f"   ❌ Unexpected Error: {str(e)}")

def test_n8n_direct():
    """Test N8N webhook directly (if running)"""
    print("\n🔗 Testing N8N Webhook Directly")
    print("=" * 50)
    
    webhook_url = "http://localhost:5678/webhook-test/chicago"
    
    try:
        # Test GET request
        print("\n📡 Direct GET Request to N8N")
        response = requests.get(webhook_url, timeout=10)
        print(f"   Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("   ✅ N8N webhook is responding")
            try:
                data = response.json()
                print(f"   Response: {json.dumps(data, indent=2)[:200]}...")
            except:
                print(f"   Response (text): {response.text[:200]}...")
        else:
            print(f"   ⚠️  N8N returned status {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("   ❌ N8N not running or webhook not configured")
        print("   💡 To set up N8N:")
        print("      1. Start N8N: npx n8n")
        print("      2. Go to http://localhost:5678")
        print("      3. Create a workflow with a Webhook node")
        print("      4. Set webhook path to: webhook-test/chicago")
        print("      5. Activate the workflow")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")

def main():
    """Run all tests"""
    print("🚀 N8N Webhook Integration Test Suite")
    print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test Flask webhook endpoint
    test_webhook_endpoint()
    
    # Test N8N directly
    test_n8n_direct()
    
    print("\n" + "=" * 50)
    print("✨ Test Suite Complete!")
    print("\n💡 Next Steps:")
    print("   1. Start your Flask app: python app.py")
    print("   2. Start N8N: npx n8n")
    print("   3. Create a webhook workflow in N8N")
    print("   4. Test via the web interface at http://localhost:4000/chat")
    print("   5. Click the ⚡ webhook button and test!")

if __name__ == "__main__":
    main()