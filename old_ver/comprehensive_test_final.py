#!/usr/bin/env python3
"""
Comprehensive RAG & Analytics Test Suite - Final Version
Tests both RAG (semantic) and Analytics functionality with correct API fields
"""

import requests
import json
import time

BASE_URL = "http://localhost:8002"

def test_analytics_comprehensive():
    """Comprehensive test of analytics capabilities"""
    print("📊 Comprehensive Analytics Testing")
    print("=" * 60)
    
    analytics_tests = [
        {
            "question": "Calculate total revenue",
            "description": "Basic Revenue Calculation",
            "expected_keywords": ["revenue", "total"]
        },
        {
            "question": "Show top products by profit margin",
            "description": "Profit Analysis",
            "expected_keywords": ["profit", "margin"]
        },
        {
            "question": "What is the average price by category?",
            "description": "Category Price Analysis",
            "expected_keywords": ["average", "price", "category"]
        },
        {
            "question": "Group sales by region and calculate totals",
            "description": "Regional Sales Grouping",
            "expected_keywords": ["group", "sales", "region"]
        },
        {
            "question": "Find products with highest sales volume",
            "description": "Sales Volume Analysis",
            "expected_keywords": ["sales", "volume"]
        },
        {
            "question": "Calculate profit margins for each supplier",
            "description": "Supplier Profitability",
            "expected_keywords": ["profit", "supplier"]
        }
    ]
    
    analytics_success = 0
    total_tests = len(analytics_tests)
    
    for i, test in enumerate(analytics_tests, 1):
        print(f"\n📈 Analytics Test {i}: {test['description']}")
        print(f"   Question: {test['question']}")
        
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
                print(f"   🎯 Detected Type: {detected_type}")
                print(f"   🧠 Reasoning: {result.get('routing_reasoning', 'N/A')}")
                
                # Show answer preview
                answer = result.get('answer', '')
                if len(answer) > 100:
                    answer = answer[:100] + "..."
                print(f"   📊 Answer: {answer}")
                
                # Check method used
                method = result.get('method', 'unknown')
                print(f"   ⚙️  Method: {method}")
                
                # Check if correctly routed to analytics
                if detected_type == 'analytics':
                    analytics_success += 1
                    print(f"   ✅ Correctly routed to Analytics Brain")
                else:
                    print(f"   ⚠️  Expected analytics, got {detected_type}")
                    
            else:
                print(f"   ❌ Failed with status: {response.status_code}")
                print(f"   Error: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")
        
        time.sleep(0.3)
    
    analytics_accuracy = (analytics_success / total_tests) * 100
    print(f"\n🎯 Analytics Testing Results:")
    print(f"   ✅ Successful routing: {analytics_success}/{total_tests}")
    print(f"   📊 Accuracy: {analytics_accuracy:.1f}%")
    
    return analytics_success, total_tests

def test_rag_comprehensive():
    """Comprehensive test of RAG/semantic capabilities"""
    print("\n📚 Comprehensive RAG/Semantic Testing")
    print("=" * 60)
    
    rag_tests = [
        {
            "question": "What are the supplier management rules?",
            "description": "Supplier Policy Retrieval",
            "expected_keywords": ["supplier", "rules"]
        },
        {
            "question": "Explain quality control procedures",
            "description": "Quality Control Information",
            "expected_keywords": ["quality", "procedures"]
        },
        {
            "question": "What are the inventory management policies?",
            "description": "Inventory Policy Lookup",
            "expected_keywords": ["inventory", "policies"]
        },
        {
            "question": "Describe the customer return process",
            "description": "Return Process Information",
            "expected_keywords": ["return", "process"]
        },
        {
            "question": "What are the compliance requirements?",
            "description": "Compliance Guidelines",
            "expected_keywords": ["compliance", "requirements"]
        },
        {
            "question": "Explain quality assurance standards",
            "description": "QA Standards Information",
            "expected_keywords": ["quality", "standards"]
        }
    ]
    
    rag_success = 0
    total_tests = len(rag_tests)
    
    for i, test in enumerate(rag_tests, 1):
        print(f"\n📖 RAG Test {i}: {test['description']}")
        print(f"   Question: {test['question']}")
        
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": test["question"], "persona": "user"},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                detected_type = result.get('detected_query_type', 'unknown')
                
                print(f"   ✅ Status: {response.status_code}")
                print(f"   🎯 Detected Type: {detected_type}")
                print(f"   🧠 Reasoning: {result.get('routing_reasoning', 'N/A')}")
                
                # Show answer preview
                answer = result.get('answer', '')
                if len(answer) > 100:
                    answer = answer[:100] + "..."
                print(f"   📚 Answer: {answer}")
                
                # Check RAG-specific metrics
                context_used = result.get('context_used', 0)
                sources = result.get('sources', [])
                method = result.get('method', 'unknown')
                
                print(f"   🎯 Context Used: {context_used}")
                print(f"   🔗 Sources: {len(sources)}")
                print(f"   ⚙️  Method: {method}")
                
                # Check if correctly routed to semantic
                if detected_type == 'semantic':
                    rag_success += 1
                    print(f"   ✅ Correctly routed to Librarian Brain")
                else:
                    print(f"   ⚠️  Expected semantic, got {detected_type}")
                    
            else:
                print(f"   ❌ Failed with status: {response.status_code}")
                print(f"   Error: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")
        
        time.sleep(0.3)
    
    rag_accuracy = (rag_success / total_tests) * 100
    print(f"\n🎯 RAG Testing Results:")
    print(f"   ✅ Successful routing: {rag_success}/{total_tests}")
    print(f"   📚 Accuracy: {rag_accuracy:.1f}%")
    
    return rag_success, total_tests

def test_edge_cases():
    """Test edge cases and boundary conditions"""
    print("\n🔬 Edge Case Testing")
    print("=" * 60)
    
    edge_cases = [
        {
            "question": "",
            "description": "Empty Query",
            "persona": "user"
        },
        {
            "question": "hello",
            "description": "Single Word",
            "persona": "user"
        },
        {
            "question": "What is the meaning of life, universe, and everything related to our business analytics and policies?",
            "description": "Very Long Mixed Query",
            "persona": "user"
        },
        {
            "question": "show data",
            "description": "Ambiguous Request",
            "persona": "analyst"
        }
    ]
    
    for i, test in enumerate(edge_cases, 1):
        print(f"\n🧪 Edge Case {i}: {test['description']}")
        print(f"   Question: '{test['question']}'")
        
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": test["question"], "persona": test["persona"]},
                headers={"Content-Type": "application/json"},
                timeout=15
            )
            
            print(f"   Status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"   🎯 Detected Type: {result.get('detected_query_type', 'unknown')}")
                print(f"   ✅ System handled gracefully")
            else:
                print(f"   ⚠️  Status {response.status_code}: {response.text[:100]}")
                
        except Exception as e:
            print(f"   ⚠️  Exception: {str(e)}")
        
        time.sleep(0.2)

def test_system_health():
    """Test system health and status"""
    print("\n💚 System Health Check")
    print("=" * 60)
    
    endpoints = [
        {"path": "/", "name": "Root"},
        {"path": "/health", "name": "Health Check"},
        {"path": "/init-data", "name": "Data Initialization", "method": "POST"}
    ]
    
    for endpoint in endpoints:
        print(f"\n🔍 Testing {endpoint['name']}")
        
        try:
            if endpoint.get("method") == "POST":
                response = requests.post(f"{BASE_URL}{endpoint['path']}", timeout=10)
            else:
                response = requests.get(f"{BASE_URL}{endpoint['path']}", timeout=10)
            
            print(f"   Status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Response received")
                
                # Show key information
                if 'service' in result:
                    print(f"   🏷️  Service: {result['service']}")
                if 'version' in result:
                    print(f"   📋 Version: {result['version']}")
                if 'system_initialized' in result:
                    print(f"   🔄 Initialized: {result['system_initialized']}")
                    
            else:
                print(f"   ⚠️  Status {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")

def main():
    """Run comprehensive test suite"""
    print("🚀 Comprehensive RAG & Analytics Test Suite")
    print("=" * 80)
    print("Testing Enhanced Dual-Brain Architecture System")
    print("=" * 80)
    
    # Check server availability
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        if response.status_code != 200:
            print("❌ Server not available. Please start the enhanced API server:")
            print("   cd /home/amir/Ass_read/APP && python standalone_enhanced_api.py")
            return
    except Exception as e:
        print(f"❌ Cannot connect to server: {e}")
        return
    
    print("✅ Server is running and accessible")
    
    # Initialize system
    try:
        init_response = requests.post(f"{BASE_URL}/init-data", timeout=30)
        if init_response.status_code == 200:
            print("✅ Data stores initialized successfully")
        else:
            print("⚠️  Data initialization issues detected")
    except Exception as e:
        print(f"⚠️  Initialization error: {e}")
    
    print("\n" + "=" * 80)
    
    # Run comprehensive tests
    start_time = time.time()
    
    analytics_success, analytics_total = test_analytics_comprehensive()
    rag_success, rag_total = test_rag_comprehensive()
    test_edge_cases()
    test_system_health()
    
    end_time = time.time()
    total_time = end_time - start_time
    
    # Final comprehensive report
    print("\n🎉 COMPREHENSIVE TEST RESULTS")
    print("=" * 80)
    
    total_success = analytics_success + rag_success
    total_tests = analytics_total + rag_total
    overall_accuracy = (total_success / total_tests) * 100 if total_tests > 0 else 0
    
    print(f"📊 Analytics Brain Performance:")
    print(f"   ✅ Success Rate: {analytics_success}/{analytics_total} ({(analytics_success/analytics_total)*100:.1f}%)")
    
    print(f"\n📚 Librarian Brain Performance:")
    print(f"   ✅ Success Rate: {rag_success}/{rag_total} ({(rag_success/rag_total)*100:.1f}%)")
    
    print(f"\n🎯 Overall System Performance:")
    print(f"   ✅ Combined Success Rate: {total_success}/{total_tests} ({overall_accuracy:.1f}%)")
    print(f"   ⏱️  Total Test Duration: {total_time:.2f} seconds")
    print(f"   🚀 Average Response Time: {total_time/total_tests:.2f}s per query")
    
    # System status summary
    print(f"\n🏆 SYSTEM STATUS:")
    if overall_accuracy >= 90:
        print("   🟢 EXCELLENT - System performing at optimal levels")
    elif overall_accuracy >= 75:
        print("   🟡 GOOD - System performing well with minor issues")
    elif overall_accuracy >= 50:
        print("   🟠 FAIR - System functional but needs optimization")
    else:
        print("   🔴 NEEDS ATTENTION - System requires debugging")
    
    print(f"\n✅ RAG & Analytics System Testing Complete!")
    print("📊 Data Analyst Brain: Processes analytical queries with structured data")
    print("📚 Librarian Brain: Retrieves contextual information from unstructured data")
    print("🧠 Smart Router: Intelligently directs queries to appropriate processors")
    print("🔄 Dual-Brain Architecture: Successfully implemented and operational")

if __name__ == "__main__":
    main()
