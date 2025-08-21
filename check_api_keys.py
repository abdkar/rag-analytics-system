#!/usr/bin/env python3
"""
API Key Configuration Checker
Checks current API key status and provides setup instructions
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / 'src'))

try:
    from config import config
except ImportError:
    print("❌ Could not import configuration module")
    print("Make sure you're running this from the APP directory")
    sys.exit(1)

def main():
    print("🔐 API KEY CONFIGURATION STATUS")
    print("=" * 60)
    
    # Check if .env file exists
    env_file = Path('.env')
    if not env_file.exists():
        print("⚠️  .env file not found!")
        print("📝 Creating .env file from template...")
        
        # Copy from config/environments/.env.template
        example_file = Path('config/environments/.env.template')
        if example_file.exists():
            with open(example_file, 'r') as src, open(env_file, 'w') as dst:
                dst.write(src.read())
            print("✅ Created .env file from config/environments/.env.template")
        else:
            print("❌ config/environments/.env.template not found either!")
            return
    
    # Get configuration status
    status = config.get_config_status()
    
    print(f"\n📊 CONFIGURATION STATUS")
    print("-" * 40)
    print(f"Environment: {status['environment']}")
    print(f"Debug Mode: {status['debug_mode']}")
    print(f"Log Level: {status['log_level']}")
    print(f"LLM Capabilities: {'✅ Enabled' if status['llm_capabilities'] else '❌ Disabled (Fallback Mode)'}")
    
    print(f"\n🔑 API KEY STATUS")
    print("-" * 40)
    
    for service, key_info in status['api_keys'].items():
        status_icon = "✅" if key_info['available'] else "❌"
        print(f"{service.upper()}: {status_icon} {key_info['status'].replace('_', ' ').title()}")
        if key_info['available']:
            print(f"   Preview: {key_info['key_preview']}")
    
    if not status['llm_capabilities']:
        print(f"\n⚠️  WARNING: No LLM API keys configured!")
        print("   System will run in fallback mode with limited functionality.")
        print("\n📝 To configure API keys:")
        print("   1. Edit the .env file in this directory")
        print("   2. Replace 'your_*_api_key_here' with your actual API keys")
        print("   3. Get API keys from:")
        print("      • Gemini: https://makersuite.google.com/app/apikey")
        print("      • OpenAI: https://platform.openai.com/api-keys")
        print("      • Anthropic: https://console.anthropic.com/")
    
    print(f"\n🚀 SYSTEM READY")
    print("-" * 40)
    if status['llm_capabilities']:
        print("✅ All systems operational with LLM capabilities")
        print("   Run: ./start_ngrok_simple.sh")
    else:
        print("⚠️  Running in fallback mode (pattern matching only)")
        print("   System will work but with limited AI capabilities")
        print("   Run: ./start_ngrok_simple.sh")
    
    return status['llm_capabilities']

if __name__ == "__main__":
    main()
