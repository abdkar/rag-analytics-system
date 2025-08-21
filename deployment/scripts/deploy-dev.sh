#!/bin/bash
# Development deployment script

set -e

echo "🔧 RAG & Analytics System - Development Deployment"
echo "=================================================="

# Check if config/environments/.env.development exists
if [ ! -f "config/environments/.env.development" ]; then
    echo "⚠️  config/environments/.env.development not found. Creating from template..."
    cp config/environments/.env.template config/environments/.env.development
    echo "📝 Please edit config/environments/.env.development with your API keys"
fi

# Copy development env to .env
cp config/environments/.env.development .env

echo "🏗️  Building development container..."
docker-compose -f docker-compose.yml -f docker-compose.dev.yml build

echo "🚀 Starting development services..."
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d

echo "⏳ Waiting for services to start..."
sleep 15

# Check health
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ Development environment is ready!"
    echo "🏠 Local URL: http://localhost:8000"
    echo "📚 API Docs: http://localhost:8000/docs"
    echo "🔧 Logs: docker-compose logs -f"
else
    echo "❌ Failed to start development environment"
    docker-compose logs
    exit 1
fi
