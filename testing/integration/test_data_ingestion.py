"""
Data Initialization Script

This script tests the data ingestion pipeline and provides status information.
Run this script to verify that both data stores are working correctly.
"""

import asyncio
import sys
import json
from pathlib import Path

# Add the src directory to Python path
sys.path.append(str(Path(__file__).parent / "src"))

from data_stores.data_manager import data_manager

async def main():
    """Main function to test data ingestion."""
    
    print("🚀 Starting Data Ingestion Test")
    print("=" * 50)
    
    # Initialize data stores
    print("📊 Initializing data stores...")
    results = await data_manager.initialize_all_stores()
    
    # Print results
    print("\n📋 Initialization Results:")
    print("-" * 30)
    
    # Analytical Store Results
    analytical_status = results["analytical_store"]["status"]
    print(f"📈 Analytical Store: {analytical_status.upper()}")
    if analytical_status == "success":
        info = results["analytical_store"]["info"]
        print(f"   - Products loaded: {info['shape'][0]}")
        print(f"   - Columns: {len(info['columns'])}")
        print(f"   - Memory usage: {info['memory_usage']:,} bytes")
    elif results["analytical_store"]["error"]:
        print(f"   - Error: {results['analytical_store']['error']}")
    
    # Vector Store Results
    vector_status = results["vector_store"]["status"]
    print(f"🔍 Vector Store: {vector_status.upper()}")
    if vector_status == "success":
        info = results["vector_store"]["info"]
        print(f"   - Text chunks: {info['total_chunks']}")
        print(f"   - Vector store loaded: {info['is_loaded']}")
    elif results["vector_store"]["error"]:
        print(f"   - Error: {results['vector_store']['error']}")
    
    # Overall Status
    overall = results["overall_status"]
    print(f"\n🎯 Overall Status: {overall.upper()}")
    
    if overall == "success":
        print("\n✅ All systems ready!")
        
        # Test analytical query
        print("\n🧪 Testing Analytical Query...")
        try:
            analytics_result = data_manager.analytical_store.calculate_aggregations(
                group_by=['country'], 
                metrics=['revenue', 'sales_volume']
            )
            print(f"   - Revenue by country: {len(analytics_result.get('results', {}))} countries")
        except Exception as e:
            print(f"   - Analytics test failed: {str(e)}")
        
        # Test semantic search
        print("\n🧪 Testing Semantic Search...")
        try:
            semantic_results = data_manager.vector_store.semantic_search(
                "What are the pricing guidelines?", 
                top_k=3
            )
            print(f"   - Found {len(semantic_results)} relevant chunks")
            if semantic_results:
                print(f"   - Top result similarity: {semantic_results[0]['similarity_score']:.3f}")
        except Exception as e:
            print(f"   - Semantic test failed: {str(e)}")
        
        # Test query routing
        print("\n🧪 Testing Query Routing...")
        test_queries = [
            "What is the total revenue by country?",
            "What are the pricing guidelines for electronics?",
            "How many products do we have in stock?",
            "Explain the supplier management rules"
        ]
        
        for query in test_queries:
            query_type, reasoning = data_manager.route_query(query)
            print(f"   - '{query[:40]}...' → {query_type}")
    
    else:
        print("\n❌ System not fully operational!")
        print("Please check the errors above and ensure:")
        print("- data/products.csv exists and is readable")
        print("- data/rules.md exists and is readable") 
        print("- All required packages are installed")
    
    print("\n" + "=" * 50)
    print("🏁 Data ingestion test completed")

if __name__ == "__main__":
    asyncio.run(main())
