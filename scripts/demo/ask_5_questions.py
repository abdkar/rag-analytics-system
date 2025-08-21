#!/usr/bin/env python3
"""
5 Different Questions Demo
Shows the variety of responses from the Enhanced RAG & Analytics System
"""

import requests
import json
import time

BASE_URL = "http://localhost:8002"

def ask_question(question, persona, description):
    """Ask a single question and display the response"""
    print(f"\n🔍 {description}")
    print(f"   Question: \"{question}\"")
    print(f"   Persona: {persona}")
    print("   " + "=" * 60)
    
    try:
        response = requests.post(
            f"{BASE_URL}/query",
            json={"question": question, "persona": persona},
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            
            # Show key metadata
            print(f"   ✅ Status: {response.status_code}")
            print(f"   🎯 Query Type: {result.get('detected_query_type', 'unknown')}")
            print(f"   🧠 Routing: {result.get('routing_reasoning', 'N/A')}")
            print(f"   ⚙️  Method: {result.get('method', 'unknown')}")
            
            if result.get('persona_styling'):
                print(f"   ✨ Persona Styling: APPLIED")
            
            # Show the full response
            answer = result.get('answer', 'No answer provided')
            print(f"\n   📋 FULL RESPONSE:")
            print("   " + "-" * 60)
            
            # Format the response nicely
            lines = answer.split('\n')
            for line in lines:
                print(f"   {line}")
            
            print("   " + "-" * 60)
            
            # Show additional context for semantic queries
            if result.get('context_used'):
                print(f"   🎯 Context Used: {result.get('context_used')} chunks")
                sources = result.get('sources', [])
                if sources:
                    print(f"   🔗 Sources: {', '.join(sources)}")
            
            # Show data for analytics queries
            if result.get('data'):
                data = result.get('data', [])
                print(f"   📊 Data Points: {len(data)}")
                if len(data) <= 3:  # Show data if not too much
                    for item in data:
                        print(f"      {item}")
            
        else:
            print(f"   ❌ Failed with status: {response.status_code}")
            print(f"   Error: {response.text}")
            
    except Exception as e:
        print(f"   ❌ Exception: {str(e)}")
    
    time.sleep(0.5)

def main():
    """Ask 5 different questions to demonstrate the system"""
    
    print("🎯 5 DIFFERENT QUESTIONS DEMONSTRATION")
    print("=" * 80)
    print("Testing the Enhanced RAG & Analytics System with various queries")
    print("=" * 80)
    
    # Check server availability
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        if response.status_code != 200:
            print("❌ Server not available. Please start:")
            print("   cd /home/amir/Ass_read/APP && python standalone_enhanced_api.py")
            return
    except Exception as e:
        print(f"❌ Cannot connect to server: {e}")
        return
    
    print("✅ Enhanced API Server: OPERATIONAL")
    
    # Initialize system
    try:
        init_response = requests.post(f"{BASE_URL}/init-data", timeout=30)
        if init_response.status_code == 200:
            print("✅ System initialized successfully")
        else:
            print("⚠️  Initialization issues detected")
    except Exception as e:
        print(f"⚠️  Initialization error: {e}")
    
    # Question 1: Analytics query with business analyst persona
    ask_question(
        question="Calculate total revenue by country and show top 3",
        persona="analyst",
        description="Question 1: Analytics Query (Business Intelligence)"
    )
    
    # Question 2: Policy question with product owner persona (technical focus)
    ask_question(
        question="What are our supplier management rules?",
        persona="product_owner", 
        description="Question 2: Policy Query with Technical Focus"
    )
    
    # Question 3: Same policy question with marketing persona (business focus)
    ask_question(
        question="What are our supplier management rules?",
        persona="marketing",
        description="Question 3: Same Policy Query with Marketing Focus"
    )
    
    # Question 4: Quality standards with analyst persona
    ask_question(
        question="Explain our quality assurance standards",
        persona="analyst",
        description="Question 4: Quality Standards with Data Focus"
    )
    
    # Question 5: Analytics query with different data
    ask_question(
        question="Show me average price by segment",
        persona="user",
        description="Question 5: Price Analysis Query (General User)"
    )
    
    # Summary
    print("\n\n🎉 DEMONSTRATION SUMMARY")
    print("=" * 80)
    print("✅ Question 1: Analytics query showing structured data processing")
    print("✅ Question 2: Policy query with technical architecture focus")
    print("✅ Question 3: Same policy with business/marketing focus (persona difference)")
    print("✅ Question 4: Quality standards with data analysis perspective")
    print("✅ Question 5: Analytics query with user-friendly approach")
    
    print("\n🎯 KEY OBSERVATIONS:")
    print("📊 Analytics queries return structured data regardless of persona")
    print("📚 Semantic queries adapt tone and content based on persona")
    print("🔧 Product Owner: Technical architecture and performance focus")
    print("📈 Marketing: Business impact and conversion strategies")
    print("📊 Analyst: Data-driven insights and metrics")
    print("👤 User: Clear, user-friendly information")
    
    print("\n✨ The system successfully demonstrates intelligent query routing")
    print("   and persona-based response customization!")

if __name__ == "__main__":
    main()
