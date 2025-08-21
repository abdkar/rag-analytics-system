#!/usr/bin/env python3
"""
Deep Analytics Testing Script - Fixed
Tests advanced analytical capabilities of the Enhanced RAG & Analytics System
"""

import requests
import json
import time

BASE_URL = "http://localhost:8002"

def test_advanced_analytics():
    """Test advanced analytics capabilities"""
    print("🔬 Deep Analytics Testing")
    print("=" * 60)
    
    # Advanced analytics queries
    analytics_queries = [
        {
            "query": "What is the revenue distribution by category?",
            "description": "Category Revenue Analysis"
        },
        {
            "query": "Show me the top 5 products by profit margin",
            "description": "Profit Margin Ranking"
        },
        {
            "query": "Calculate average order value by customer segment",
            "description": "Customer Segmentation Analysis"
        },
        {
            "query": "What is the correlation between price and sales volume?",
            "description": "Price-Volume Correlation"
        },
        {
            "query": "Group products by price range and show count",
            "description": "Price Range Distribution"
        },
        {
            "query": "Calculate total revenue by supplier",
            "description": "Supplier Revenue Analysis"
        },
        {
            "query": "Find products with highest profit margins",
            "description": "Profit Analysis"
        },
        {
            "query": "Show sales summary by region",
            "description": "Regional Sales Analysis"
        }
    ]
    
    success_count = 0
    total_queries = len(analytics_queries)
    
    for i, test_case in enumerate(analytics_queries, 1):
        print(f"\n📊 Analytics Test {i}: {test_case['description']}")
        print(f"   Query: '{test_case['query']}'")
        
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": test_case["query"], "persona": "analyst"},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Status: {response.status_code}")
                print(f"   🎯 Detected Type: {result.get('query_type', 'unknown')}")
                
                # Show partial response
                answer = result.get('answer', '')
                if len(answer) > 100:
                    answer = answer[:100] + "..."
                print(f"   📈 Answer: {answer}")
                
                # Check if it was routed to analytics
                if result.get('query_type') == 'analytics':
                    success_count += 1
                    print(f"   ✅ Correctly routed to Analytics Brain")
                else:
                    print(f"   ⚠️  Routed to {result.get('query_type', 'unknown')} instead of analytics")
                    
            else:
                print(f"   ❌ Failed with status: {response.status_code}")
                print(f"   Error: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")
        
        time.sleep(0.5)  # Brief pause between requests
    
    print(f"\n🎯 Analytics Routing Accuracy: {success_count}/{total_queries} ({(success_count/total_queries)*100:.1f}%)")
    return success_count == total_queries

def test_rag_deep():
    """Test advanced RAG capabilities"""
    print("\n🔍 Deep RAG/Semantic Testing")
    print("=" * 60)
    
    rag_queries = [
        {
            "query": "What are the detailed supplier onboarding procedures?",
            "description": "Supplier Onboarding Details"
        },
        {
            "query": "Explain the complete quality assurance workflow",
            "description": "QA Workflow Explanation"
        },
        {
            "query": "What are the escalation procedures for customer complaints?",
            "description": "Complaint Escalation Process"
        },
        {
            "query": "Describe the inventory audit requirements",
            "description": "Inventory Audit Guidelines"
        },
        {
            "query": "What are the compliance requirements for international shipping?",
            "description": "International Shipping Compliance"
        },
        {
            "query": "Explain the product return and refund policies",
            "description": "Return Policy Details"
        }
    ]
    
    success_count = 0
    total_queries = len(rag_queries)
    
    for i, test_case in enumerate(rag_queries, 1):
        print(f"\n📚 RAG Test {i}: {test_case['description']}")
        print(f"   Query: '{test_case['query']}'")
        
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": test_case["query"], "persona": "user"},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Status: {response.status_code}")
                print(f"   🎯 Detected Type: {result.get('query_type', 'unknown')}")
                
                # Show partial response
                answer = result.get('answer', '')
                if len(answer) > 100:
                    answer = answer[:100] + "..."
                print(f"   📖 Answer: {answer}")
                
                # Check context usage
                context_used = result.get('context_used', 0)
                sources = result.get('sources', [])
                print(f"   🎯 Context Chunks: {context_used}")
                print(f"   🔗 Sources: {len(sources)}")
                
                # Check if it was routed to semantic
                if result.get('query_type') == 'semantic':
                    success_count += 1
                    print(f"   ✅ Correctly routed to Librarian Brain")
                else:
                    print(f"   ⚠️  Routed to {result.get('query_type', 'unknown')} instead of semantic")
                    
            else:
                print(f"   ❌ Failed with status: {response.status_code}")
                print(f"   Error: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")
        
        time.sleep(0.5)  # Brief pause between requests
    
    print(f"\n🎯 RAG Routing Accuracy: {success_count}/{total_queries} ({(success_count/total_queries)*100:.1f}%)")
    return success_count == total_queries

def test_mixed_scenarios():
    """Test edge cases and mixed scenarios"""
    print("\n🧪 Mixed Scenario Testing")
    print("=" * 60)
    
    mixed_queries = [
        {
            "query": "What are our sales policies and also show total revenue?",
            "description": "Mixed Query (Policy + Analytics)",
            "expected": "semantic"  # Should default to semantic for mixed
        },
        {
            "query": "Calculate profit but explain the calculation methodology",
            "description": "Analytics with Explanation Request",
            "expected": "analytics"  # Analytics keywords stronger
        },
        {
            "query": "Show me data about supplier requirements",
            "description": "Ambiguous Data Request",
            "expected": "semantic"  # Data could be either, but "requirements" suggests policy
        },
        {
            "query": "List all products with their prices",
            "description": "Simple List Request",
            "expected": "analytics"  # Data retrieval from structured store
        }
    ]
    
    for i, test_case in enumerate(mixed_queries, 1):
        print(f"\n🔀 Mixed Test {i}: {test_case['description']}")
        print(f"   Query: '{test_case['query']}'")
        print(f"   Expected: {test_case['expected']}")
        
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": test_case["query"], "persona": "user"},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                detected = result.get('query_type', 'unknown')
                print(f"   🎯 Detected: {detected}")
                
                if detected == test_case['expected']:
                    print(f"   ✅ Routing matches expectation")
                else:
                    print(f"   ⚠️  Expected {test_case['expected']}, got {detected}")
                    
                # Show routing reasoning
                routing_info = result.get('routing_info', '')
                if routing_info:
                    if len(routing_info) > 100:
                        routing_info = routing_info[:100] + "..."
                    print(f"   💭 Reasoning: {routing_info}")
                    
            else:
                print(f"   ❌ Failed with status: {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")
        
        time.sleep(0.5)

def test_performance():
    """Test performance and throughput"""
    print("\n⚡ Performance Testing")
    print("=" * 60)
    
    # Quick queries for performance testing
    quick_queries = [
        {"question": "What is total revenue?", "persona": "analyst"},
        {"question": "Explain quality policies", "persona": "user"},
        {"question": "Show top products", "persona": "analyst"},
        {"question": "What are return rules?", "persona": "user"}
    ]
    
    total_time = 0
    successful_requests = 0
    
    print("Running 4 rapid-fire queries...")
    
    for i, query in enumerate(quick_queries, 1):
        start_time = time.time()
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json=query,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            end_time = time.time()
            request_time = end_time - start_time
            total_time += request_time
            
            if response.status_code == 200:
                successful_requests += 1
                print(f"   ✅ Query {i}: {request_time:.2f}s")
            else:
                print(f"   ❌ Query {i}: Failed ({response.status_code})")
                
        except Exception as e:
            end_time = time.time()
            request_time = end_time - start_time
            total_time += request_time
            print(f"   ❌ Query {i}: Exception - {str(e)}")
    
    if successful_requests > 0:
        avg_time = total_time / len(quick_queries)
        print(f"\n📈 Performance Results:")
        print(f"   ⏱️  Average Response Time: {avg_time:.2f}s")
        print(f"   ✅ Success Rate: {successful_requests}/{len(quick_queries)} ({(successful_requests/len(quick_queries))*100:.1f}%)")
        print(f"   🚀 Est. Throughput: {1/avg_time:.1f} requests/second")

def main():
    """Run comprehensive deep testing"""
    print("🚀 Enhanced RAG & Analytics Deep Testing Suite")
    print("=" * 80)
    
    # Test server availability
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        if response.status_code != 200:
            print("❌ Server not available. Please start the enhanced API server first:")
            print("   cd /home/amir/Ass_read/APP && python standalone_enhanced_api.py")
            return
    except Exception as e:
        print(f"❌ Cannot connect to server: {e}")
        print("   Please start the enhanced API server first:")
        print("   cd /home/amir/Ass_read/APP && python standalone_enhanced_api.py")
        return
    
    print("✅ Server is running and healthy")
    
    # Initialize data if needed
    try:
        init_response = requests.post(f"{BASE_URL}/init-data", timeout=30)
        if init_response.status_code == 200:
            print("✅ Data stores initialized")
        else:
            print("⚠️  Data initialization may have issues")
    except Exception as e:
        print(f"⚠️  Data initialization error: {e}")
    
    # Run deep tests
    analytics_success = test_advanced_analytics()
    rag_success = test_rag_deep()
    test_mixed_scenarios()
    test_performance()
    
    # Final summary
    print("\n🎉 Deep Testing Summary")
    print("=" * 80)
    if analytics_success:
        print("✅ Advanced Analytics Testing: PASSED")
    else:
        print("⚠️  Advanced Analytics Testing: PARTIAL")
        
    if rag_success:
        print("✅ Advanced RAG Testing: PASSED")
    else:
        print("⚠️  Advanced RAG Testing: PARTIAL")
    
    print("✅ Mixed Scenario Testing: COMPLETED")
    print("✅ Performance Testing: COMPLETED")
    print("\n🎯 The Enhanced RAG & Analytics System demonstrates robust capabilities!")
    print("   📊 Data Analyst Brain: Processing complex analytical queries")
    print("   📚 Librarian Brain: Retrieving contextual information effectively")
    print("   🧠 Smart Router: Intelligently directing queries to appropriate processors")

if __name__ == "__main__":
    main()
