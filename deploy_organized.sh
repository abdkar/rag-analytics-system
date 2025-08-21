#!/bin/bash
# Convenience deployment script for organized structure

echo "🚀 Starting organized deployment..."
cd "$(dirname "$0")"

# Check environment
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found!"
    echo "📝 Creating .env from template..."
    cp config/environments/.env.template .env
    echo "✅ Created .env file from template"
    echo "⚠️  Please edit .env file with your actual API keys"
    exit 1
fi

# Start the API server directly (since Docker might not be available)
echo "🚀 Starting RAG & Analytics API..."
python3 standalone_enhanced_api.py

