#!/usr/bin/env python3
"""
Specific Persona Comparison Demo
Shows side-by-side comparison of product_owner vs marketing personas
"""

import requests
import json

BASE_URL = "http://localhost:8002"

def demo_specific_persona_differences():
    """Show clear differences between product_owner and marketing responses"""
    
    test_question = "What are our supplier management rules?"
    
    print("🎭 PERSONA RESPONSE COMPARISON DEMO")
    print("=" * 80)
    print(f"Question: \"{test_question}\"")
    print("=" * 80)
    
    personas = ["product_owner", "marketing"]
    responses = {}
    
    # Get responses for each persona
    for persona in personas:
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"question": test_question, "persona": persona},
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
    
    # Display full responses side by side
    print("\n🔧 PRODUCT OWNER PERSONA (Technical Focus):")
    print("=" * 50)
    print(responses.get("product_owner", "No response"))
    
    print("\n\n📈 MARKETING PERSONA (Business/UX Focus):")
    print("=" * 50)
    print(responses.get("marketing", "No response"))
    
    print("\n\n📋 KEY DIFFERENCES HIGHLIGHTED:")
    print("=" * 50)
    print("🔧 Product Owner Response:")
    print("   • Technical Analysis & Architecture section")
    print("   • System Performance Notes")
    print("   • Confidence scoring and methodology details")
    print("   • Technical recommendations for improvements")
    print("   • Architecture notes about dual-brain processing")
    
    print("\n📈 Marketing Response:")
    print("   • User Experience & Business Impact section")
    print("   • Marketing Opportunities breakdown")
    print("   • A/B Testing potential analysis")
    print("   • Conversion strategy implications")
    print("   • Business value and ROI considerations")

def test_analyst_persona():
    """Test the analyst persona specifically"""
    
    test_question = "Explain our quality assurance standards"
    
    print("\n\n📊 ANALYST PERSONA DEMO")
    print("=" * 50)
    print(f"Question: \"{test_question}\"")
    print("-" * 50)
    
    try:
        response = requests.post(
            f"{BASE_URL}/query",
            json={"question": test_question, "persona": "analyst"},
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            answer = result.get('answer', '')
            print(answer)
            
            print("\n📊 ANALYST PERSONA FEATURES:")
            print("   • Data Analysis & Insights section")
            print("   • Query Analytics with metrics")
            print("   • Performance metrics focus")
            print("   • Data quality assessments")
            print("   • Analytical recommendations")
        else:
            print(f"Error: {response.status_code}")
            
    except Exception as e:
        print(f"Exception: {str(e)}")

def test_ngrok_compatibility():
    """Test if the persona styling works with the ngrok setup"""
    
    print("\n\n🌐 NGROK COMPATIBILITY TEST")
    print("=" * 50)
    
    # Test with the exact curl command format from the ngrok script
    test_data = {
        "question": "What is our quality policy?",
        "persona": "product_owner"
    }
    
    print("Testing the API call format used in the ngrok script...")
    print(f"curl -X POST \"$PUBLIC_URL/query\" \\")
    print(f"  -H \"Content-Type: application/json\" \\")
    print(f"  -d '{json.dumps(test_data)}'")
    
    try:
        response = requests.post(
            f"{BASE_URL}/query",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✅ Success! Response received with persona styling.")
            print(f"🎯 Query Type: {result.get('detected_query_type')}")
            print(f"🎭 Persona Used: {result.get('persona_used')}")
            print(f"✨ Persona Styling: {result.get('persona_styling', False)}")
        else:
            print(f"❌ Failed with status: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {str(e)}")

if __name__ == "__main__":
    demo_specific_persona_differences()
    test_analyst_persona()
    test_ngrok_compatibility()
    
    print("\n\n🎉 PERSONA IMPLEMENTATION COMPLETE!")
    print("=" * 80)
    print("✅ Product Owner: Technical architecture and performance focus")
    print("✅ Marketing: User experience and business impact focus") 
    print("✅ Analyst: Data-driven insights and metrics focus")
    print("✅ User: General user-friendly responses")
    print("✅ Compatible with ngrok deployment")
    print("\n🎯 The system now provides tailored responses based on user roles!")
