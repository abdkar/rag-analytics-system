#!/bin/bash
# Deployment Readiness Check

set -e

echo "🚀 DEPLOYMENT READINESS CHECK"
echo "=============================="

# Check 1: API Keys
echo "1. Checking API Keys..."
if python3 check_api_keys.py | grep -q "LLM Capabilities: ✅ Enabled"; then
    echo "   ✅ API keys configured"
else
    echo "   ❌ API keys not properly configured"
    exit 1
fi

# Check 2: Environment Configuration
echo "2. Checking Environment..."
if [ -f ".env" ]; then
    source .env
    if [ "$APP_ENV" = "production" ]; then
        echo "   ✅ Production environment active"
    else
        echo "   ⚠️  Non-production environment: $APP_ENV"
    fi
else
    echo "   ❌ No .env file found"
    exit 1
fi

# Check 3: Docker Configuration
echo "3. Checking Docker setup..."
if [ -f "Dockerfile" ] && [ -f "docker-compose.yml" ]; then
    echo "   ✅ Docker configuration ready"
else
    echo "   ❌ Docker configuration missing"
    exit 1
fi

# Check 4: Required Files
echo "4. Checking required files..."
required_files=(
    "standalone_enhanced_api.py"
    "requirements.txt"
    "src/config.py"
    "data/products.csv"
    "data/rules.md"
)

all_good=true
for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo "   ✅ $file"
    else
        echo "   ❌ $file"
        all_good=false
    fi
done

if [ "$all_good" = false ]; then
    echo "❌ Some required files are missing"
    exit 1
fi

echo ""
echo "✅ DEPLOYMENT READY!"
echo "Run: ./deploy.sh"
