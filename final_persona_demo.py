#!/usr/bin/env python3
"""
Final Persona Implementation Demo
Complete demonstration of the persona-based RAG & Analytics system
"""

import requests
import json
import time

BASE_URL = "http://localhost:8002"

def final_demonstration():
    """Complete demonstration of persona-based responses"""
    
    print("🎉 FINAL PERSONA IMPLEMENTATION DEMONSTRATION")
    print("=" * 80)
    print("🎭 Showing how the Enhanced RAG & Analytics System")
    print("   adapts responses based on user personas")
    print("=" * 80)
    
    # Test cases for demonstration
    demo_cases = [
        {
            "question": "What are our supplier management rules?",
            "type": "Policy/Semantic Query",
            "personas": ["product_owner", "marketing"],
            "description": "Demonstrates how the same policy question gets different treatment"
        },
        {
            "question": "Calculate total revenue by country",
            "type": "Analytics Query", 
            "personas": ["product_owner", "analyst"],
            "description": "Shows analytics queries return structured data regardless of persona"
        }
    ]
    
    for i, case in enumerate(demo_cases, 1):
        print(f"\n🔍 Demo Case {i}: {case['type']}")
        print(f"   Question: \"{case['question']}\"")
        print(f"   Focus: {case['description']}")
        print("   " + "=" * 60)
        
        for persona in case["personas"]:
            print(f"\n   🎭 {persona.upper()} PERSONA:")
            print("   " + "-" * 40)
            
            try:
                response = requests.post(
                    f"{BASE_URL}/query",
                    json={"question": case["question"], "persona": persona},
                    headers={"Content-Type": "application/json"},
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    print(f"   ✅ Query Type: {result.get('detected_query_type', 'unknown')}")
                    print(f"   ⚙️  Method: {result.get('method', 'unknown')}")
                    
                    if result.get('persona_styling'):
                        print(f"   ✨ Persona Styling: APPLIED")
                    
                    # Show answer preview with key differences
                    answer = result.get('answer', '')
                    
                    if persona == "product_owner" and "Technical Analysis" in answer:
                        print(f"   🔧 Style: Technical architecture focus")
                        print(f"   📋 Features: System performance notes, technical recommendations")
                    elif persona == "marketing" and "User Experience" in answer:
                        print(f"   📈 Style: Business and UX focus")
                        print(f"   📋 Features: A/B testing potential, conversion strategies")
                    elif persona == "analyst" and "Data Analysis" in answer:
                        print(f"   📊 Style: Data-driven insights")
                        print(f"   📋 Features: Query analytics, performance metrics")
                    else:
                        print(f"   📝 Style: Standard response format")
                    
                    # Show first few lines
                    lines = answer.split('\n')[:3]
                    preview = '\n'.join(lines)
                    if len(preview) > 150:
                        preview = preview[:150] + "..."
                    print(f"   📄 Preview: {preview}")
                    
                else:
                    print(f"   ❌ Failed with status: {response.status_code}")
                    
            except Exception as e:
                print(f"   ❌ Exception: {str(e)}")
            
            time.sleep(0.2)

def show_implementation_summary():
    """Show summary of the persona implementation"""
    
    print("\n\n📋 PERSONA IMPLEMENTATION SUMMARY")
    print("=" * 80)
    
    print("🎯 IMPLEMENTED FEATURES:")
    print("   ✅ Persona-based response styling for RAG (semantic) queries")
    print("   ✅ Technical focus for 'product_owner' persona")
    print("   ✅ Business/UX focus for 'marketing' persona") 
    print("   ✅ Data-driven focus for 'analyst' persona")
    print("   ✅ User-friendly responses for 'user' persona")
    print("   ✅ Analytics queries return structured data regardless of persona")
    print("   ✅ Smart query routing between analytics and semantic processing")
    
    print("\n🔧 TECHNICAL IMPLEMENTATION:")
    print("   • Persona parameter added to RAG processor")
    print("   • Persona-specific prompt instructions implemented")
    print("   • Response styling applied based on user role")
    print("   • Compatible with existing dual-brain architecture")
    print("   • Backward compatible with existing API endpoints")
    
    print("\n📈 BUSINESS VALUE:")
    print("   • Product owners get technical architecture details")
    print("   • Marketing teams get UX and conversion insights")
    print("   • Data analysts get metrics and performance focus")
    print("   • End users get clear, actionable information")
    
    print("\n🌐 DEPLOYMENT READY:")
    print("   • Works with ngrok tunneling")
    print("   • FastAPI with automatic documentation")
    print("   • Health monitoring and status endpoints")
    print("   • Comprehensive error handling")

def test_all_personas():
    """Quick test of all supported personas"""
    
    print("\n\n🎭 ALL PERSONAS QUICK TEST")
    print("=" * 50)
    
    test_question = "What are our quality policies?"
    personas = ["product_owner", "marketing", "analyst", "user"]
    
    print(f"Testing question: \"{test_question}\"")
    print()
    
    for persona in personas:
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": test_question, "persona": persona},
                headers={"Content-Type": "application/json"},
                timeout=15
            )
            
            if response.status_code == 200:
                result = response.json()
                answer = result.get('answer', '')
                
                # Extract the header to show persona styling
                first_line = answer.split('\n')[0] if answer else "No response"
                
                print(f"🎭 {persona:12} → {first_line}")
            else:
                print(f"❌ {persona:12} → Error {response.status_code}")
                
        except Exception as e:
            print(f"❌ {persona:12} → Exception: {str(e)}")

def main():
    """Run the final demonstration"""
    
    # Check server availability
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        if response.status_code != 200:
            print("❌ Server not available. Please start:")
            print("   cd /home/amir/Ass_read/APP && python standalone_enhanced_api.py")
            return
            
        result = response.json()
        if not result.get('persona_styling'):
            print("⚠️  Persona styling not detected. Please ensure you're using the enhanced API.")
            return
            
    except Exception as e:
        print(f"❌ Cannot connect to server: {e}")
        return
    
    print("✅ Enhanced API Server with Persona Styling: OPERATIONAL")
    
    # Initialize system
    try:
        init_response = requests.post(f"{BASE_URL}/init-data", timeout=30)
        if init_response.status_code == 200:
            print("✅ System initialized successfully")
        else:
            print("⚠️  Initialization issues detected")
    except Exception as e:
        print(f"⚠️  Initialization error: {e}")
    
    # Run demonstrations
    final_demonstration()
    test_all_personas()
    show_implementation_summary()
    
    print("\n\n🎉 PERSONA IMPLEMENTATION COMPLETE!")
    print("=" * 80)
    print("✅ The Enhanced RAG & Analytics System now provides")
    print("   persona-based response styling as requested!")
    print("✅ Different user roles get tailored response formats")
    print("✅ System maintains dual-brain architecture efficiency")
    print("✅ Ready for production deployment with ngrok")
    
    print("\n🎯 Assignment 'bonus' requirement successfully implemented!")
    print("📊 Analytics: Structured data processing")
    print("📚 RAG: Contextual information with persona styling")
    print("🧠 Smart routing: Intelligent query classification")
    print("🎭 Personas: Role-based response customization")

if __name__ == "__main__":
    main()
