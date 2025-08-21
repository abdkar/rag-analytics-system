#!/usr/bin/env python3
"""
API Response Analysis - Check actual response format
"""

import requests
import json

BASE_URL = "http://localhost:8002"

def analyze_api_response():
    """Analyze the actual API response structure"""
    
    test_queries = [
        {"question": "What is total revenue?", "persona": "analyst", "type": "analytics"},
        {"question": "Explain quality policies", "persona": "user", "type": "semantic"}
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n🔍 Test {i}: {query['type'].upper()} Query")
        print(f"   Question: {query['question']}")
        print(f"   Persona: {query['persona']}")
        
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": query["question"], "persona": query["persona"]},
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            print(f"   Status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"   Raw Response Keys: {list(result.keys())}")
                
                # Print full response structure
                print("   Full Response:")
                print("   " + "-" * 50)
                for key, value in result.items():
                    if isinstance(value, str) and len(value) > 100:
                        print(f"   {key}: {value[:100]}...")
                    else:
                        print(f"   {key}: {value}")
                print("   " + "-" * 50)
            else:
                print(f"   Error: {response.text}")
                
        except Exception as e:
            print(f"   Exception: {str(e)}")
        
        print()

def test_routing_endpoint():
    """Test the dedicated routing endpoint"""
    print("\n🧠 Testing Route Endpoint")
    print("=" * 50)
    
    test_queries = [
        "Calculate total sales",
        "Explain return policies"
    ]
    
    for query in test_queries:
        print(f"\n🔍 Routing Test: '{query}'")
        try:
            response = requests.post(
                f"{BASE_URL}/route",
                json={"question": query, "persona": "user"},
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            print(f"   Status: {response.status_code}")
            if response.status_code == 200:
                result = response.json()
                print(f"   Response: {result}")
            else:
                print(f"   Error: {response.text}")
                
        except Exception as e:
            print(f"   Exception: {str(e)}")

if __name__ == "__main__":
    print("🔬 API Response Structure Analysis")
    print("=" * 60)
    
    analyze_api_response()
    test_routing_endpoint()
