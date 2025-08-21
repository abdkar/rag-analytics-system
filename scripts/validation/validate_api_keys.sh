#!/bin/bash
# Validate API Keys Before Deployment

set -e

echo "🔍 API KEY VALIDATION"
echo "===================="

# Check current .env
if [ ! -f ".env" ]; then
    echo "❌ No .env file found!"
    exit 1
fi

# Load current environment
source .env

# Validate Gemini key
if [ "$GEMINI_API_KEY" = "your_gemini_api_key_here" ] || [ -z "$GEMINI_API_KEY" ]; then
    echo "❌ GEMINI_API_KEY not configured"
    exit 1
else
    echo "✅ GEMINI_API_KEY configured (${GEMINI_API_KEY:0:12}...)"
fi

# Validate Ngrok token
if [ "$NGROK_AUTHTOKEN" = "your_ngrok_authtoken_here" ] || [ -z "$NGROK_AUTHTOKEN" ]; then
    echo "❌ NGROK_AUTHTOKEN not configured"
    exit 1
else
    echo "✅ NGROK_AUTHTOKEN configured (${NGROK_AUTHTOKEN:0:12}...)"
fi

echo "✅ All required API keys are configured!"
