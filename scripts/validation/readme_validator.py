#!/usr/bin/env python3
"""
README Validation Script
Tests all examples in the README to ensure they work correctly
"""

import requests
import json
import time
import sys
from typing import Dict, List, Any

def test_health_endpoint():
    """Test the health endpoint"""
    print("🔍 Testing health endpoint...")
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data.get('status', 'unknown')}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def test_query_examples():
    """Test the query examples from README"""
    print("\n🔍 Testing query examples...")
    
    examples = [
        {
            "question": "What are the top 5 products by revenue?",
            "persona": "analyst",
            "expected_type": "analytics"
        },
        {
            "question": "What are the business rules for pricing?", 
            "persona": "marketing",
            "expected_type": "semantic"
        },
        {
            "question": "What are the top 3 products by revenue?",
            "persona": "analyst", 
            "expected_type": "analytics"
        }
    ]
    
    success_count = 0
    for i, example in enumerate(examples, 1):
        print(f"\n   📊 Example {i}: {example['question'][:50]}...")
        try:
            response = requests.post(
                "http://localhost:8000/query",
                json=example,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                detected_type = data.get('detected_query_type', 'unknown')
                
                # Validate response structure
                required_fields = ['question_asked', 'persona_used', 'detected_query_type', 
                                 'routing_reasoning', 'answer', 'method', 'system_status']
                
                missing_fields = [field for field in required_fields if field not in data]
                if missing_fields:
                    print(f"   ❌ Missing fields: {missing_fields}")
                    continue
                
                print(f"   ✅ Status: {response.status_code}")
                print(f"   ✅ Detected: {detected_type}")
                print(f"   ✅ Persona: {data.get('persona_used')}")
                print(f"   ✅ Method: {data.get('method')}")
                
                # Check if detection matches expectation
                if detected_type == example['expected_type']:
                    print(f"   ✅ Routing correct: {detected_type}")
                else:
                    print(f"   ⚠️  Routing unexpected: got {detected_type}, expected {example['expected_type']}")
                
                success_count += 1
            else:
                print(f"   ❌ HTTP {response.status_code}: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print(f"\n✅ Query examples: {success_count}/{len(examples)} passed")
    return success_count == len(examples)

def test_route_examples():
    """Test the route endpoint examples"""
    print("\n🔍 Testing route examples...")
    
    examples = [
        {"question": "What are the top products?", "persona": "analyst"},
        {"question": "Calculate total sales by region", "persona": "analyst"},  
        {"question": "What are the return policies?", "persona": "user"}
    ]
    
    success_count = 0
    for i, example in enumerate(examples, 1):
        print(f"\n   🧠 Route Example {i}: {example['question'][:50]}...")
        try:
            response = requests.post(
                "http://localhost:8000/route",
                json=example,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                
                # Validate response structure
                required_fields = ['question_asked', 'persona_used', 'detected_query_type',
                                 'routing_reasoning', 'status']
                
                missing_fields = [field for field in required_fields if field not in data]
                if missing_fields:
                    print(f"   ❌ Missing fields: {missing_fields}")
                    continue
                
                print(f"   ✅ Status: {response.status_code}")
                print(f"   ✅ Detected: {data.get('detected_query_type')}")
                print(f"   ✅ Reasoning: {data.get('routing_reasoning')[:50]}...")
                print(f"   ✅ Route Status: {data.get('status')}")
                
                success_count += 1
            else:
                print(f"   ❌ HTTP {response.status_code}: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print(f"\n✅ Route examples: {success_count}/{len(examples)} passed")
    return success_count == len(examples)

def test_persona_differences():
    """Test that different personas give different responses"""
    print("\n🔍 Testing persona differences...")
    
    question = "What are the top 3 products by revenue?"
    personas = ["analyst", "marketing", "user", "product_owner"]
    
    responses = {}
    success_count = 0
    
    for persona in personas:
        print(f"\n   🎭 Testing {persona} persona...")
        try:
            response = requests.post(
                "http://localhost:8000/query",
                json={"question": question, "persona": persona},
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                responses[persona] = data.get('answer', '')
                print(f"   ✅ {persona}: Response received ({len(data.get('answer', ''))} chars)")
                success_count += 1
            else:
                print(f"   ❌ {persona}: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ {persona}: Error {e}")
    
    # Check if responses are different
    unique_responses = len(set(responses.values()))
    if unique_responses > 1:
        print(f"\n✅ Personas produce different responses: {unique_responses} unique responses")
        return True
    else:
        print(f"\n⚠️  All personas produce identical responses")
        return False

def test_init_data():
    """Test the init-data endpoint"""
    print("\n🔍 Testing init-data endpoint...")
    try:
        response = requests.post("http://localhost:8000/init-data", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Init data: {data.get('message', 'Success')}")
            
            results = data.get('results', {})
            overall_status = results.get('overall_status', 'unknown')
            print(f"✅ Overall status: {overall_status}")
            
            return overall_status == 'success'
        else:
            print(f"❌ Init data failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Init data error: {e}")
        return False

def main():
    """Main validation function"""
    print("🧪 README VALIDATION - Testing All Examples", flush=True)
    print("=" * 60, flush=True)
    
    # Check if server is running
    print("Starting health check...", flush=True)
    if not test_health_endpoint():
        print("\n❌ Server not running. Please start with:")
        print("   ./deploy-dev.sh")
        print("   # or")
        print("   python3 standalone_enhanced_api.py")
        sys.exit(1)
    
    # Run all tests
    tests = [
        ("Health Check", test_health_endpoint),
        ("Init Data", test_init_data),
        ("Query Examples", test_query_examples), 
        ("Route Examples", test_route_examples),
        ("Persona Differences", test_persona_differences)
    ]
    
    results = {}
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"❌ {test_name} failed with error: {e}")
            results[test_name] = False
    
    # Summary
    print(f"\n{'='*60}")
    print("📊 VALIDATION SUMMARY")
    print("=" * 60)
    
    passed = sum(results.values())
    total = len(results)
    
    for test_name, success in results.items():
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}")
    
    print(f"\n🎯 Overall: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    
    if passed == total:
        print("🎉 All README examples are working correctly!")
        sys.exit(0)
    else:
        print("⚠️  Some examples need attention. Check the output above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
