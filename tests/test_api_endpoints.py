#!/usr/bin/env python3
"""
Test Enhanced FastAPI Application
Tests the complete RAG & Analytics API with HTTP requests
"""

import requests
import json
import time
import subprocess
import os
import signal
from pathlib import Path

def start_server():
    """Start the FastAPI server"""
    return subprocess.Popen([
        "python3", "main.py"
    ], cwd="/home/amir/Ass_read/APP")

def test_api_endpoints():
    """Test all API endpoints"""
    base_url = "http://localhost:8000"
    
    print("🚀 Testing Enhanced RAG & Analytics API")
    print("=" * 50)
    
    # Wait for server to be ready
    print("⏳ Waiting for server to start...")
    for i in range(10):
        try:
            response = requests.get(f"{base_url}/", timeout=2)
            if response.status_code == 200:
                print("✅ Server is ready!")
                break
        except:
            time.sleep(1)
    else:
        print("❌ Server failed to start")
        return
    
    # Test 1: Root endpoint
    print("\n🔍 Test 1: Root Endpoint")
    try:
        response = requests.get(f"{base_url}/")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 2: Health check
    print("\n🔍 Test 2: Health Check")
    try:
        response = requests.get(f"{base_url}/health")
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Service: {data['service']}")
        print(f"System Status: {data['data_stores']['system_initialized']}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 3: Initialize data
    print("\n🔍 Test 3: Initialize Data")
    try:
        response = requests.post(f"{base_url}/init-data")
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Message: {data['message']}")
        overall_status = data['results']['overall_status']
        print(f"Overall Status: {overall_status}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 4: Analytics Query
    print("\n🔍 Test 4: Analytics Query")
    try:
        query_data = {
            "question": "What is the total revenue by country?",
            "persona": "data_analyst"
        }
        response = requests.post(f"{base_url}/query", json=query_data)
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Question: {data['question_asked']}")
        print(f"Query Type: {data['detected_query_type']}")
        print(f"Answer: {data.get('answer', 'No answer')[:100]}...")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 5: Semantic Query
    print("\n🔍 Test 5: Semantic Query")
    try:
        query_data = {
            "question": "Explain the supplier management rules",
            "persona": "operations_manager"
        }
        response = requests.post(f"{base_url}/query", json=query_data)
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Question: {data['question_asked']}")
        print(f"Query Type: {data['detected_query_type']}")
        print(f"Answer: {data.get('answer', 'No answer')[:100]}...")
        print(f"Context Used: {data.get('context_used', 0)}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 6: Query Routing
    print("\n🔍 Test 6: Query Routing Test")
    try:
        query_data = {
            "question": "Show me average price by segment",
            "persona": "analyst"
        }
        response = requests.post(f"{base_url}/route", json=query_data)
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Question: {data['question_asked']}")
        print(f"Detected Type: {data['detected_query_type']}")
        print(f"Routing Reasoning: {data['routing_reasoning']}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print(f"\n🎉 API testing completed!")
    print("=" * 50)

if __name__ == "__main__":
    server_process = None
    try:
        # Start server
        print("🔧 Starting FastAPI server...")
        server_process = start_server()
        time.sleep(3)
        
        # Test endpoints
        test_api_endpoints()
        
    except KeyboardInterrupt:
        print("\n⏹️  Testing interrupted")
    finally:
        # Clean up
        if server_process:
            print("\n🛑 Stopping server...")
            server_process.terminate()
            try:
                server_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server_process.kill()
