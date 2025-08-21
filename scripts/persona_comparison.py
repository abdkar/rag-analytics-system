#!/usr/bin/env python3
"""
Persona Comparison Demo
Shows how the same question gets different styled responses based on persona
"""

import requests

# Try local first, then public URL
LOCAL_URL = "http://localhost:8000"
PUBLIC_URL = "https://0363e25b2200.ngrok-free.app"

def get_persona_response(question: str, persona: str) -> str:
    """Get response for a specific persona"""
    # Try local URL first
    for base_url in [LOCAL_URL, PUBLIC_URL]:
        try:
            response = requests.post(
                f"{base_url}/query",
                json={"question": question, "persona": persona},
                timeout=10
            )
            if response.status_code == 200:
                return response.json().get('answer', 'No answer')
            elif response.status_code == 404:
                continue  # Try next URL
            return f"Error: {response.status_code}"
        except requests.exceptions.RequestException:
            continue  # Try next URL
    return "Error: Could not connect to API"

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
