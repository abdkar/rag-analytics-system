#!/bin/bash
# Production deployment script for RAG & Analytics System

set -e  # Exit on any error

echo "🚀 RAG & Analytics System - Production Deployment"
echo "=================================================="

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found!"
    echo "📝 Creating .env from template..."
    cp config/environments/.env.template .env
    echo "✅ Created .env file from template"
    echo "⚠️  Please edit .env file with your actual API keys before continuing"
    echo "   Required: GEMINI_API_KEY, NGROK_AUTHTOKEN"
    exit 1
fi

# Check for required API keys
source .env
if [ "$GEMINI_API_KEY" = "your_gemini_api_key_here" ] || [ -z "$GEMINI_API_KEY" ]; then
    echo "❌ GEMINI_API_KEY not configured in .env file"
    echo "📝 Please set your Gemini API key in .env file"
    exit 1
fi

if [ "$NGROK_AUTHTOKEN" = "your_ngrok_authtoken_here" ] || [ -z "$NGROK_AUTHTOKEN" ]; then
    echo "❌ NGROK_AUTHTOKEN not configured in .env file"
    echo "📝 Please set your ngrok authtoken in .env file"
    exit 1
fi

echo "✅ Environment configuration validated"

# Build and start with Docker Compose
echo "🔧 Building and starting services..."
docker-compose down --remove-orphans
docker-compose build --no-cache
docker-compose up -d

echo "⏳ Waiting for services to start..."
sleep 10

# Check service health
echo "🔍 Checking service health..."
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ API service is healthy"
else
    echo "❌ API service is not responding"
    echo "📋 Service logs:"
    docker-compose logs rag-analytics
    exit 1
fi

# Get ngrok URL if available
echo "🌐 Checking for public URL..."
if curl -f http://localhost:4040/api/tunnels > /dev/null 2>&1; then
    PUBLIC_URL=$(curl -s http://localhost:4040/api/tunnels | python3 -c "import sys,json; data=json.load(sys.stdin); print(data['tunnels'][0]['public_url'] if data['tunnels'] else 'No tunnel')")
    if [ "$PUBLIC_URL" != "No tunnel" ]; then
        echo "🎉 Public URL: $PUBLIC_URL"
        echo "📚 API Documentation: $PUBLIC_URL/docs"
    fi
fi

echo ""
echo "🎉 DEPLOYMENT SUCCESSFUL!"
echo "========================="
echo "🏠 Local URL: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo "🔧 Health Check: http://localhost:8000/health"
echo "🌐 Ngrok Interface: http://localhost:4040"
echo ""
echo "📋 Useful Commands:"
echo "   View logs: docker-compose logs -f"
echo "   Stop services: docker-compose down"
echo "   Restart: docker-compose restart"
echo "   Rebuild: docker-compose build --no-cache"
