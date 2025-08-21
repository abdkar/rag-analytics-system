#!/usr/bin/env python3
"""
Test Complete Enhanced RAG & Analytics Pipeline
Tests the full dual-brain architecture with data loading and query processing
"""

import sys
import os
import asyncio
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from data_stores.enhanced_data_manager import EnhancedDataManager

async def test_complete_pipeline():
    """Test the complete enhanced pipeline"""
    
    print("🚀 Testing Complete Enhanced RAG & Analytics Pipeline")
    print("=" * 60)
    
    # Initialize manager
    manager = EnhancedDataManager()
    
    # Step 1: Initialize all data stores
    print("\n📊 Step 1: Initializing Data Stores...")
    print("-" * 40)
    
    init_results = await manager.initialize_all_stores()
    
    # Print initialization results
    for store_name, store_result in init_results.items():
        if store_name == "overall_status":
            continue
            
        status = store_result["status"]
        print(f"📈 {store_name.replace('_', ' ').title()}: {status.upper()}")
        
        if status == "success" and "info" in store_result:
            info = store_result["info"]
            if "rows" in info:  # Analytics
                print(f"   - Rows: {info['rows']}")
                print(f"   - Columns: {info['columns']}")
            elif "total_chunks" in info:  # RAG
                print(f"   - Text chunks: {info['total_chunks']}")
        elif store_result.get("error"):
            print(f"   - Error: {store_result['error']}")
    
    overall_status = init_results["overall_status"]
    print(f"\n🎯 Overall Status: {overall_status.upper()}")
    
    if overall_status not in ["success", "partial"]:
        print("❌ System not ready for testing")
        return
    
    # Step 2: Test Analytics Queries
    print("\n📊 Step 2: Testing Analytics Queries...")
    print("-" * 40)
    
    analytics_queries = [
        "What is the total revenue by country?",
        "Show me average price by segment",
        "What is the total sales volume?"
    ]
    
    for query in analytics_queries:
        print(f"\n🔍 Query: '{query}'")
        try:
            result = await manager.process_query(query, "data_analyst")
            print(f"   ✅ Type: {result.get('detected_query_type', 'unknown')}")
            
            if "error" in result:
                print(f"   ❌ Error: {result['error']}")
            else:
                print(f"   📊 Answer: {result.get('answer', 'No answer')[:100]}...")
                if "data" in result:
                    print(f"   📈 Data points: {len(result['data']) if isinstance(result['data'], list) else 1}")
                    
        except Exception as e:
            print(f"   ❌ Exception: {e}")
    
    # Step 3: Test Semantic Queries
    print("\n📚 Step 3: Testing Semantic Queries...")
    print("-" * 40)
    
    semantic_queries = [
        "Explain the supplier management rules",
        "Tell me about inventory policies",
        "What are the quality guidelines?"
    ]
    
    for query in semantic_queries:
        print(f"\n🔍 Query: '{query}'")
        try:
            result = await manager.process_query(query, "operations_manager")
            print(f"   ✅ Type: {result.get('detected_query_type', 'unknown')}")
            
            if "error" in result:
                print(f"   ❌ Error: {result['error']}")
            else:
                print(f"   📚 Answer: {result.get('answer', 'No answer')[:100]}...")
                print(f"   🎯 Context used: {result.get('context_used', 0)}")
                print(f"   🔗 Sources: {len(result.get('sources', []))}")
                    
        except Exception as e:
            print(f"   ❌ Exception: {e}")
    
    # Step 4: System Status
    print("\n🔧 Step 4: System Status...")
    print("-" * 40)
    
    status = manager.get_system_status()
    print(f"🏁 System Initialized: {status['is_initialized']}")
    print(f"📊 Analytics Capability: {status['capabilities']['analytics_queries']}")
    print(f"🔍 Semantic Search: {status['capabilities']['semantic_search']}")
    print(f"🤖 LLM Integration: {status['capabilities']['llm_integration']}")
    
    print(f"\n🎉 Complete pipeline test finished!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_complete_pipeline())
