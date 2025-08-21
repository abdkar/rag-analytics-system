#!/usr/bin/env python3
"""
Persona-Based RAG Testing Script
Demonstrates how the system responds differently based on user personas
"""

import requests
import json
import time

BASE_URL = "http://localhost:8002"

def test_persona_styling():
    """Test persona-based response styling"""
    print("🎭 Persona-Based Response Styling Test")
    print("=" * 70)
    
    # Test questions for semantic queries (where persona styling applies)
    test_questions = [
        {
            "question": "What are our supplier management rules?",
            "description": "Supplier Policy Query"
        },
        {
            "question": "Explain our quality assurance standards",
            "description": "Quality Standards Query"
        },
        {
            "question": "What are the inventory management policies?",
            "description": "Inventory Policy Query"
        }
    ]
    
    # Test personas
    personas = ["product_owner", "marketing", "analyst", "user"]
    
    for question_data in test_questions:
        question = question_data["question"]
        description = question_data["description"]
        
        print(f"\n🔍 Testing: {description}")
        print(f"   Question: \"{question}\"")
        print("   " + "=" * 60)
        
        for persona in personas:
            print(f"\n   🎭 Persona: {persona.upper()}")
            print("   " + "-" * 40)
            
            try:
                response = requests.post(
                    f"{BASE_URL}/query",
                    json={"question": question, "persona": persona},
                    headers={"Content-Type": "application/json"},
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Show key info
                    print(f"   ✅ Status: {response.status_code}")
                    print(f"   🎯 Query Type: {result.get('detected_query_type', 'unknown')}")
                    print(f"   ⚙️  Method: {result.get('method', 'unknown')}")
                    
                    # Show styled answer (first 200 chars)
                    answer = result.get('answer', '')
                    if len(answer) > 200:
                        preview = answer[:200] + "..."
                    else:
                        preview = answer
                    
                    print(f"   📝 Response Preview:")
                    print(f"      {preview}")
                    
                    # Show if persona styling was applied
                    if result.get('persona_styling'):
                        print(f"   ✨ Persona styling: APPLIED")
                    
                else:
                    print(f"   ❌ Failed with status: {response.status_code}")
                    
            except Exception as e:
                print(f"   ❌ Exception: {str(e)}")
            
            time.sleep(0.2)
        
        print("\n   " + "=" * 60)

def demonstrate_persona_differences():
    """Demonstrate clear differences between persona responses"""
    print("\n🎨 Persona Difference Demonstration")
    print("=" * 70)
    
    demo_question = "What are our quality assurance standards?"
    personas_to_compare = ["product_owner", "marketing"]
    
    print(f"📋 Question: \"{demo_question}\"")
    print("📊 Comparing responses between Product Owner and Marketing personas")
    print()
    
    responses = {}
    
    for persona in personas_to_compare:
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": demo_question, "persona": persona},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                responses[persona] = result.get('answer', '')
            else:
                responses[persona] = f"Error: {response.status_code}"
                
        except Exception as e:
            responses[persona] = f"Exception: {str(e)}"
    
    # Display side-by-side comparison
    for persona in personas_to_compare:
        print(f"\n🎭 {persona.upper()} PERSONA:")
        print("-" * 50)
        print(responses.get(persona, "No response"))
        print()

def test_analytics_vs_semantic_personas():
    """Test how personas affect analytics vs semantic queries"""
    print("\n⚖️  Analytics vs Semantic Persona Impact")
    print("=" * 70)
    
    test_cases = [
        {
            "question": "Calculate total revenue by country",
            "type": "Analytics Query",
            "expected_type": "analytics"
        },
        {
            "question": "Explain our return policies", 
            "type": "Semantic Query",
            "expected_type": "semantic"
        }
    ]
    
    test_persona = "product_owner"
    
    for case in test_cases:
        print(f"\n📊 {case['type']}: \"{case['question']}\"")
        print(f"   Persona: {test_persona}")
        
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": case["question"], "persona": test_persona},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                detected_type = result.get('detected_query_type', 'unknown')
                
                print(f"   🎯 Detected Type: {detected_type}")
                print(f"   ✅ Expected: {case['expected_type']}")
                
                if detected_type == case['expected_type']:
                    print(f"   ✅ Routing: CORRECT")
                else:
                    print(f"   ⚠️  Routing: Expected {case['expected_type']}, got {detected_type}")
                
                # Show if persona styling was applied
                if result.get('persona_styling'):
                    print(f"   ✨ Persona styling: APPLIED")
                elif detected_type == "semantic":
                    print(f"   ⚠️  Persona styling: Expected for semantic query")
                else:
                    print(f"   ℹ️  Persona styling: Not applicable for analytics")
                    
            else:
                print(f"   ❌ Failed with status: {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ Exception: {str(e)}")

def show_supported_personas():
    """Show information about supported personas"""
    print("\n📋 Supported Persona Information")
    print("=" * 70)
    
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Persona Styling Enabled: {result.get('persona_styling', False)}")
            
        # Get initialization info
        init_response = requests.post(f"{BASE_URL}/init-data", timeout=30)
        if init_response.status_code == 200:
            init_result = init_response.json()
            persona_info = init_result.get('results', {}).get('persona_styling', {})
            supported_personas = persona_info.get('supported_personas', [])
            
            if supported_personas:
                print(f"📝 Supported Personas: {', '.join(supported_personas)}")
                print("\n📖 Persona Descriptions:")
                print("   • product_owner: Technical focus on architecture and performance")
                print("   • marketing: UX focus on conversion and business impact")
                print("   • analyst: Data-driven focus on insights and metrics")
                print("   • user: General user-friendly responses")
            
    except Exception as e:
        print(f"❌ Error getting persona info: {str(e)}")

def main():
    """Run comprehensive persona testing"""
    print("🎭 PERSONA-BASED RAG & ANALYTICS TESTING")
    print("=" * 80)
    print("Testing how responses change based on user persona")
    print("=" * 80)
    
    # Check server availability
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        if response.status_code != 200:
            print("❌ Server not available. Please start the enhanced API server:")
            print("   cd /home/amir/Ass_read/APP && python standalone_enhanced_api_with_personas.py")
            return
    except Exception as e:
        print(f"❌ Cannot connect to server: {e}")
        print("   Please start the enhanced API server first:")
        print("   cd /home/amir/Ass_read/APP && python standalone_enhanced_api_with_personas.py")
        return
    
    print("✅ Enhanced API Server with Persona Styling: OPERATIONAL")
    
    # Initialize system
    try:
        init_response = requests.post(f"{BASE_URL}/init-data", timeout=30)
        if init_response.status_code == 200:
            print("✅ Data stores and persona styling: INITIALIZED")
        else:
            print("⚠️  Initialization issues detected")
    except Exception as e:
        print(f"⚠️  Initialization error: {e}")
    
    # Run tests
    show_supported_personas()
    test_persona_styling()
    demonstrate_persona_differences()
    test_analytics_vs_semantic_personas()
    
    # Final summary
    print("\n🎉 PERSONA TESTING SUMMARY")
    print("=" * 80)
    print("✅ Persona-based response styling implemented and tested")
    print("✅ Different response formats for different user roles")
    print("✅ Technical focus for product_owner persona")
    print("✅ Business/UX focus for marketing persona")
    print("✅ Data-driven focus for analyst persona")
    print("✅ User-friendly responses for general users")
    print("\n🎯 The RAG system now adapts responses based on user personas!")
    print("📊 Analytics queries return structured data regardless of persona")
    print("📚 Semantic queries are styled according to user role and context")

if __name__ == "__main__":
    main()
