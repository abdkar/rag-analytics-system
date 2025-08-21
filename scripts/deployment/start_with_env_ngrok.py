#!/usr/bin/env python3
"""
Start ngrok using authtoken from .env file
This demonstrates how to use the consolidated API key configuration
"""

import os
import subprocess
import sys
from pathlib import Path
from dotenv import load_dotenv

def setup_ngrok_from_env():
    """Configure ngrok using authtoken from .env file"""
    # Load environment variables
    load_dotenv()
    
    ngrok_token = os.getenv('NGROK_AUTHTOKEN')
    
    if not ngrok_token:
        print("❌ NGROK_AUTHTOKEN not found in .env file!")
        print("📝 Please add your ngrok authtoken to the .env file:")
        print("   NGROK_AUTHTOKEN=your_ngrok_token_here")
        return False
    
    try:
        # Set ngrok authtoken
        result = subprocess.run(
            ['ngrok', 'config', 'add-authtoken', ngrok_token],
            capture_output=True,
            text=True,
            check=True
        )
        
        print("✅ Ngrok authtoken configured from .env file")
        print(f"   Token preview: {ngrok_token[:12]}...{ngrok_token[-4:]}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error setting ngrok authtoken: {e}")
        return False
    except FileNotFoundError:
        print("❌ ngrok command not found. Please install ngrok first.")
        return False

def start_ngrok_tunnel(port=8000):
    """Start ngrok tunnel for the specified port"""
    try:
        print(f"🌐 Starting ngrok tunnel for port {port}...")
        
        # Start ngrok tunnel
        subprocess.run(['ngrok', 'http', str(port)], check=True)
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting ngrok tunnel: {e}")
        return False
    except KeyboardInterrupt:
        print("\n🛑 Ngrok tunnel stopped by user")
        return True

def main():
    print("🔧 Ngrok Setup from .env Configuration")
    print("=" * 50)
    
    # Setup ngrok from .env
    if setup_ngrok_from_env():
        print("\n🚀 Starting ngrok tunnel...")
        start_ngrok_tunnel()
    else:
        print("❌ Failed to configure ngrok from .env file")
        sys.exit(1)

if __name__ == "__main__":
    main()
