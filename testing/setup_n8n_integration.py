#!/usr/bin/env python3
"""
Setup script for N8N webhook integration
This script helps you set up and test the N8N webhook integration
"""

import os
import sys
import subprocess
import time
import requests
import json
from pathlib import Path

def check_requirements():
    """Check if required dependencies are installed"""
    print("🔍 Checking Requirements...")
    
    # Check Python packages
    required_packages = ['requests', 'flask', 'flask-cors']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"   ✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"   ❌ {package} (missing)")
    
    if missing_packages:
        print(f"\n📦 Installing missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("   ✅ Packages installed successfully")
        except subprocess.CalledProcessError:
            print("   ❌ Failed to install packages")
            return False
    
    return True

def check_flask_app():
    """Check if Flask app is running"""
    print("\n🌐 Checking Flask Application...")
    
    try:
        response = requests.get("http://localhost:4000/api/health", timeout=5)
        if response.status_code == 200:
            print("   ✅ Flask app is running on port 4000")
            return True
        else:
            print(f"   ⚠️  Flask app responded with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("   ❌ Flask app not running on port 4000")
        print("   💡 Start it with: python app.py")
        return False
    except Exception as e:
        print(f"   ❌ Error checking Flask app: {str(e)}")
        return False

def check_n8n():
    """Check if N8N is running"""
    print("\n🔗 Checking N8N...")
    
    try:
        response = requests.get("http://localhost:5678", timeout=5)
        if response.status_code == 200:
            print("   ✅ N8N is running on port 5678")
            return True
        else:
            print(f"   ⚠️  N8N responded with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("   ❌ N8N not running on port 5678")
        print("   💡 Start it with: npx n8n")
        return False
    except Exception as e:
        print(f"   ❌ Error checking N8N: {str(e)}")
        return False

def test_webhook_integration():
    """Test the webhook integration"""
    print("\n🧪 Testing Webhook Integration...")
    
    webhook_url = "http://localhost:5678/webhook-test/chicago"
    flask_endpoint = "http://localhost:4000/api/webhook"
    
    test_payload = {
        "webhook_url": webhook_url,
        "method": "GET"
    }
    
    try:
        response = requests.post(
            flask_endpoint,
            json=test_payload,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            print("   ✅ Webhook integration working!")
            print(f"   Processing Time: {data.get('processing_time', 'N/A')}s")
            return True
        else:
            data = response.json()
            error_msg = data.get('error', 'Unknown error')
            error_code = data.get('error_code', 'No error code')
            
            if error_code == "CONNECTION_ERROR":
                print("   ⚠️  Webhook integration works, but N8N webhook not configured")
                print("   💡 Create a webhook workflow in N8N with path: webhook-test/chicago")
                return True
            else:
                print(f"   ❌ Webhook test failed: {error_msg}")
                return False
                
    except Exception as e:
        print(f"   ❌ Error testing webhook: {str(e)}")
        return False

def create_example_workflow():
    """Create example N8N workflow file"""
    print("\n📄 Creating Example N8N Workflow...")
    
    workflow_file = Path("n8n_example_workflow.json")
    
    if workflow_file.exists():
        print("   ✅ Example workflow file already exists")
        print(f"   📁 Location: {workflow_file.absolute()}")
        print("   💡 Import this file in N8N to get started quickly")
        return True
    else:
        print("   ❌ Example workflow file not found")
        return False

def print_setup_instructions():
    """Print setup instructions"""
    print("\n" + "=" * 60)
    print("🚀 N8N WEBHOOK INTEGRATION SETUP COMPLETE!")
    print("=" * 60)
    
    print("\n📋 NEXT STEPS:")
    print("\n1️⃣ Start Your Applications:")
    print("   • Flask App: python app.py")
    print("   • N8N: npx n8n")
    
    print("\n2️⃣ Set Up N8N Webhook:")
    print("   • Go to http://localhost:5678")
    print("   • Create a new workflow")
    print("   • Import the example workflow: n8n_example_workflow.json")
    print("   • OR manually create:")
    print("     - Add Webhook node")
    print("     - Set path: webhook-test/chicago")
    print("     - Set method: GET")
    print("     - Add Respond to Webhook node")
    print("     - Activate the workflow")
    
    print("\n3️⃣ Test the Integration:")
    print("   • Go to http://localhost:4000/chat")
    print("   • Click the ⚡ webhook button")
    print("   • Click 'Call Webhook'")
    print("   • See the response in your chat!")
    
    print("\n4️⃣ Advanced Usage:")
    print("   • Modify the N8N workflow to add your logic")
    print("   • Use POST method to send data to N8N")
    print("   • Connect to databases, APIs, and other services")
    print("   • Create multiple webhook endpoints for different functions")
    
    print("\n📚 Documentation:")
    print("   • Read: N8N_WEBHOOK_INTEGRATION_GUIDE.md")
    print("   • Test: python test_n8n_webhook.py")
    
    print("\n✨ Happy Automating!")

def main():
    """Main setup function"""
    print("🔧 N8N Webhook Integration Setup")
    print("=" * 40)
    
    # Check requirements
    if not check_requirements():
        print("\n❌ Setup failed: Missing requirements")
        return
    
    # Check Flask app
    flask_running = check_flask_app()
    
    # Check N8N
    n8n_running = check_n8n()
    
    # Test webhook integration if both are running
    if flask_running and n8n_running:
        test_webhook_integration()
    elif flask_running:
        print("\n⚠️  Flask is running but N8N is not")
        print("   Start N8N with: npx n8n")
    elif n8n_running:
        print("\n⚠️  N8N is running but Flask is not")
        print("   Start Flask with: python app.py")
    else:
        print("\n⚠️  Neither Flask nor N8N is running")
        print("   Start both applications to test the integration")
    
    # Create example workflow
    create_example_workflow()
    
    # Print instructions
    print_setup_instructions()

if __name__ == "__main__":
    main()