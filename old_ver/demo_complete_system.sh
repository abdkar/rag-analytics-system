#!/bin/bash

# 🎯 Complete Data Ingestion & Storage Demo
# This script demonstrates all the features we've implemented

echo "🎉 Step 1: Data Ingestion & Storage - COMPLETE DEMO"
echo "=================================================================="

# Get the current ngrok URL
PUBLIC_URL="https://a703f75d27e8.ngrok-free.app"

echo "🌍 Your API is live at: $PUBLIC_URL"
echo "📚 Interactive docs: $PUBLIC_URL/docs"
echo ""

# Test 1: Basic Health Check
echo "🔍 Test 1: Basic Health Check"
echo "------------------------------"
curl -s "$PUBLIC_URL/" | python3 -c "import json,sys; print(json.dumps(json.load(sys.stdin), indent=2))"
echo ""

# Test 2: Query Routing - Analytics
echo "🧮 Test 2: Analytics Query Detection"  
echo "-------------------------------------"
echo "Question: 'What is the total revenue by country?'"
curl -s -X POST "$PUBLIC_URL/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the total revenue by country?", "persona": "business_analyst"}' | \
  python3 -c "import json,sys; data=json.load(sys.stdin); print(f\"✅ Detected: {data['detected_query_type']} query\")"
echo ""

# Test 3: Query Routing - Semantic  
echo "🔍 Test 3: Semantic Query Detection"
echo "------------------------------------"
echo "Question: 'What are the pricing guidelines for electronics?'"
curl -s -X POST "$PUBLIC_URL/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the pricing guidelines for electronics?", "persona": "product_manager"}' | \
  python3 -c "import json,sys; data=json.load(sys.stdin); print(f\"✅ Detected: {data['detected_query_type']} query\")"
echo ""

# Test 4: More Query Examples
echo "🎯 Test 4: Additional Query Type Detection"
echo "-------------------------------------------"

queries=(
  "How many products are in stock?"
  "Show me the average price by segment"  
  "Explain the supplier management rules"
  "What is the total sales volume?"
  "Tell me about inventory policies"
)

personas=(
  "inventory_manager"
  "data_analyst" 
  "operations_manager"
  "sales_director"
  "warehouse_supervisor"
)

for i in "${!queries[@]}"; do
    query="${queries[$i]}"
    persona="${personas[$i]}"
    echo "📝 Question: '$query'"
    
    result=$(curl -s -X POST "$PUBLIC_URL/query" \
      -H "Content-Type: application/json" \
      -d "{\"question\": \"$query\", \"persona\": \"$persona\"}")
    
    query_type=$(echo "$result" | python3 -c "import json,sys; data=json.load(sys.stdin); print(data['detected_query_type'])")
    echo "   💡 Detected: $query_type"
    echo ""
done

echo "🎊 Demo Complete!"
echo "=================================================================="
echo ""
echo "📋 Summary of What We Built:"
echo "✅ Structured Data Store (20 products loaded)"
echo "✅ Unstructured Data Store (business rules loaded)"  
echo "✅ Smart Query Routing (analytics vs semantic)"
echo "✅ FastAPI Integration with ngrok tunnel"
echo "✅ Comprehensive error handling"
echo "✅ Real-time status monitoring"
echo ""
echo "🚀 Next Steps Available:"
echo "   - Implement actual analytical computations"
echo "   - Add real vector embeddings and similarity search"
echo "   - Create response generation for both query types"
echo ""
echo "🌍 Your API: $PUBLIC_URL"
echo "📖 Docs: $PUBLIC_URL/docs"
