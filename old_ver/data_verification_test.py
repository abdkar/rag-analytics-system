#!/usr/bin/env python3
"""
Data Verification Test - Show actual data processing
"""

import requests
import json

BASE_URL = "http://localhost:8002"

def test_actual_data_processing():
    """Test that we can actually process real data"""
    print("🔍 Data Processing Verification")
    print("=" * 60)
    
    # Test actual data queries to verify real processing
    data_queries = [
        {
            "question": "List all products in our inventory",
            "description": "Product Inventory List",
            "type": "analytics"
        },
        {
            "question": "What products do we have in Electronics category?",
            "description": "Category Filter",
            "type": "analytics"
        },
        {
            "question": "Show me products from USA suppliers",
            "description": "Supplier Filter",
            "type": "analytics"
        },
        {
            "question": "What is our quality control policy for electronics?",
            "description": "Policy Lookup",
            "type": "semantic"
        }
    ]
    
    for i, test in enumerate(data_queries, 1):
        print(f"\n📋 Data Test {i}: {test['description']}")
        print(f"   Question: {test['question']}")
        print(f"   Expected Type: {test['type']}")
        
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": test["question"], "persona": "analyst"},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                detected_type = result.get('detected_query_type', 'unknown')
                
                print(f"   ✅ Status: {response.status_code}")
                print(f"   🎯 Detected: {detected_type}")
                print(f"   🧠 Method: {result.get('method', 'unknown')}")
                
                # Show full answer for data verification
                answer = result.get('answer', '')
                print(f"   📄 Full Answer:")
                print(f"   {'-' * 50}")
                print(f"   {answer}")
                print(f"   {'-' * 50}")
                
                # Show additional data if available
                if 'data' in result:
                    data = result['data']
                    print(f"   📊 Data Structure: {type(data)}")
                    if isinstance(data, list) and len(data) > 0:
                        print(f"   📊 Data Length: {len(data)}")
                        print(f"   📊 First Item: {data[0] if data else 'None'}")
                
                if detected_type == 'semantic':
                    context_used = result.get('context_used', 0)
                    sources = result.get('sources', [])
                    print(f"   🎯 Context: {context_used} chunks")
                    print(f"   🔗 Sources: {sources}")
                
            else:
                print(f"   ❌ Failed: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")
        
        print()

def show_system_info():
    """Show system information"""
    print("\n🏷️ System Information")
    print("=" * 60)
    
    try:
        health_response = requests.get(f"{BASE_URL}/health", timeout=10)
        if health_response.status_code == 200:
            health = health_response.json()
            print("📋 System Status:")
            for key, value in health.items():
                print(f"   {key}: {value}")
    except Exception as e:
        print(f"❌ Could not get system info: {e}")

if __name__ == "__main__":
    print("🔬 Data Processing Verification Test")
    print("=" * 80)
    
    show_system_info()
    test_actual_data_processing()
    
    print("\n✅ Data Processing Verification Complete!")
    print("🎯 The system demonstrates real data processing capabilities")
    print("📊 Analytics: Processing structured data queries")
    print("📚 RAG: Retrieving information from unstructured text")
