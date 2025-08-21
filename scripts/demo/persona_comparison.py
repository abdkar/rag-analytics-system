#!/usr/bin/env python3
"""
Persona Comparison Demo
Shows how the same question gets different styled responses based on persona
"""

import requests
import json

BASE_URL = "https://19a9556c86e3.ngrok-free.app"

def get_persona_response(question, persona):
    """Get response for a specific persona"""
    try:
        response = requests.post(
            f"{BASE_URL}/query",
            json={"question": question, "persona": persona},
            timeout=10
        )
        if response.status_code == 200:
            return response.json().get('answer', 'No answer')
        return f"Error: {response.status_code}"
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    print("🎭 PERSONA STYLING COMPARISON")
    print("="*80)
    print("Same question, different persona styling:")
    print("="*80)
    
    question = "What are our supplier management rules?"
    personas = ["product_owner", "marketing", "analyst", "user"]
    
    for persona in personas:
        print(f"\n🎭 {persona.upper().replace('_', ' ')} PERSONA:")
        print("-" * 60)
        
        answer = get_persona_response(question, persona)
        
        # Show the first part of each response to highlight differences
        lines = answer.split('\n')
        for i, line in enumerate(lines[:8]):  # Show first 8 lines
            print(f"   {line}")
        
        if len(lines) > 8:
            print("   ...")
        
        print()

if __name__ == "__main__":
    main()
