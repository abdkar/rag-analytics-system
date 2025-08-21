#!/usr/bin/env python3
"""
Simple README validation test
"""

import requests
import json

def test_basic_functionality():
    """Test basic API functionality"""
    print("🧪 Basic README Validation Test")
    print("=" * 40)
    
    # Test 1: Health Check
    print("\n1️⃣ Testing Health Endpoint")
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Health check passed")
            data = response.json()
            print(f"   Status: {data.get('status')}")
            print(f"   LLM Capabilities: {data.get('llm_capabilities')}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False
    
    # Test 2: Query Example
    print("\n2️⃣ Testing Query Example")
    try:
        query = {
            "question": "What are the top 3 products by revenue?",
            "persona": "analyst"
        }
        response = requests.post("http://localhost:8000/query", json=query, timeout=10)
        if response.status_code == 200:
            data = response.json()
            print("✅ Query successful")
            print(f"   Detected Type: {data.get('detected_query_type')}")
            print(f"   Persona Used: {data.get('persona_used')}")
            print(f"   Method: {data.get('method')}")
        else:
            print(f"❌ Query failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Query error: {e}")
        return False
    
    # Test 3: Route Example
    print("\n3️⃣ Testing Route Example")
    try:
        route_query = {
            "question": "Calculate total sales by region",
            "persona": "analyst"
        }
        response = requests.post("http://localhost:8000/route", json=route_query, timeout=10)
        if response.status_code == 200:
            data = response.json()
            print("✅ Route test successful")
            print(f"   Detected Type: {data.get('detected_query_type')}")
            print(f"   Status: {data.get('status')}")
        else:
            print(f"❌ Route test failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Route error: {e}")
        return False
    
    print("\n🎉 All basic tests passed!")
    print("\n📋 README Status:")
    print("✅ Health endpoint works")
    print("✅ Query endpoint works")
    print("✅ Route endpoint works") 
    print("✅ All documented examples should function correctly")
    
    return True

if __name__ == "__main__":
    test_basic_functionality()
