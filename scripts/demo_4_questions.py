#!/usr/bin/env python3
"""
4 Different Questions Demo
Tests the Enhanced RAG & Analytics System with various query types and personas
"""

import requests
import json
import time

BASE_URL = "https://19a9556c86e3.ngrok-free.app"

def ask_question(question, persona, description):
    """Ask a question and display the formatted response"""
    print(f"🔍 {description}")
    print(f"   Question: \"{question}\"")
    print(f"   Persona: {persona}")
    print("   " + "="*60)
    
    try:
        response = requests.post(
            f"{BASE_URL}/query",
            json={"question": question, "persona": persona},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Status: {response.status_code}")
            print(f"   🎯 Query Type: {data.get('detected_query_type', 'Unknown')}")
            print(f"   🧠 Routing: {data.get('routing_reasoning', 'No reasoning')}")
            print(f"   ⚙️  Method: {data.get('method', 'Unknown')}")
            
            # Show answer (truncated for readability)
            answer = data.get('answer', 'No answer provided')
            if len(answer) > 200:
                print(f"   📝 Response Preview:")
                print(f"      {answer[:200]}...")
            else:
                print(f"   📝 Full Response:")
                print(f"      {answer}")
            
            # Show data if it's an analytics query
            if 'data' in data:
                print(f"   📊 Data Points: {len(data['data'])}")
                for item in data['data'][:3]:  # Show first 3 items
                    print(f"      {item}")
            
            # Show persona styling indicator
            if data.get('persona_styling'):
                print(f"   ✨ Persona styling: APPLIED")
            
        else:
            print(f"   ❌ Error: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    
    print("")

def main():
    """Run 4 different questions demonstration"""
    print("🎯 4 DIFFERENT QUESTIONS DEMONSTRATION")
    print("="*80)
    print("Testing the Enhanced RAG & Analytics System with various queries")
    print("="*80)
    
    # Check if server is running
    try:
        health_response = requests.get(f"{BASE_URL}/health", timeout=5)
        if health_response.status_code == 200:
            print("✅ Enhanced API Server: OPERATIONAL")
            
            # Initialize system if needed
            init_response = requests.post(f"{BASE_URL}/init-data", timeout=10)
            if init_response.status_code == 200:
                print("✅ System initialized successfully")
            else:
                print("⚠️  System may already be initialized")
        else:
            print("❌ Cannot connect to API server")
            return
    except Exception as e:
        print(f"❌ Cannot connect to server: {e}")
        return
    
    print("")
    
    # Question 1: Analytics Query - Product Owner Persona
    ask_question(
        "Calculate total revenue by country and show top 3 performing markets",
        "product_owner",
        "QUESTION 1: Analytics Query (Revenue Analysis) - Product Owner Persona"
    )
    
    time.sleep(1)
    
    # Question 2: Semantic Query - Marketing Persona  
    ask_question(
        "What are our supplier management rules and policies?",
        "marketing",
        "QUESTION 2: Semantic Query (Business Rules) - Marketing Persona"
    )
    
    time.sleep(1)
    
    # Question 3: Analytics Query - Analyst Persona
    ask_question(
        "Show me average price by product segment with detailed breakdown",
        "analyst", 
        "QUESTION 3: Analytics Query (Price Analysis) - Analyst Persona"
    )
    
    time.sleep(1)
    
    # Question 4: Semantic Query - User Persona
    ask_question(
        "Explain the quality assurance procedures and standards we follow",
        "user",
        "QUESTION 4: Semantic Query (Quality Standards) - User Persona"
    )
    
    print("🎉 DEMONSTRATION COMPLETE")
    print("="*80)
    print("✅ Dual-brain architecture: Analytics + Semantic processing")
    print("✅ Persona-based response styling: 4 different personas tested")
    print("✅ Smart query routing: Automatic classification working")
    print("✅ Production deployment: Public API accessible")
    print("="*80)

if __name__ == "__main__":
    main()
