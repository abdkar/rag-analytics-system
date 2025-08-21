#!/bin/bash

# 🔧 Fix Path References After Organization
echo "🔧 Fixing path references in deployment scripts..."

# Update deploy.sh
cd /home/amir/Ass_read/APP
sed -i 's|cp config/environments/.env.template .env|cp ../../config/environments/.env.template ../../.env|g' deployment/scripts/deploy.sh
sed -i 's|source .env|source ../../.env|g' deployment/scripts/deploy.sh
sed -i 's|docker-compose|cd ../../ && docker-compose -f deployment/docker/docker-compose.yml|g' deployment/scripts/deploy.sh

# Update deploy-dev.sh
sed -i 's|cp config/environments/.env.template .env|cp ../../config/environments/.env.template ../../.env|g' deployment/scripts/deploy-dev.sh
sed -i 's|source .env|source ../../.env|g' deployment/scripts/deploy-dev.sh
sed -i 's|docker-compose|cd ../../ && docker-compose -f deployment/docker/docker-compose.dev.yml|g' deployment/scripts/deploy-dev.sh

# Create a convenience script in root for easy deployment
cat > deploy_organized.sh << 'EOF'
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

EOF

chmod +x deploy_organized.sh

# Create organized run script
cat > run_organized.sh << 'EOF'
#!/bin/bash
# Organized script runner

SCRIPT_TYPE="$1"
SCRIPT_NAME="$2"

case "$SCRIPT_TYPE" in
    "deploy")
        echo "🚀 Running deployment script: $SCRIPT_NAME"
        cd deployment/scripts/
        ./"$SCRIPT_NAME"
        ;;
    "test")
        echo "🧪 Running test: $SCRIPT_NAME"
        cd testing/integration/
        python3 "$SCRIPT_NAME"
        ;;
    "demo")
        echo "🎭 Running demo: $SCRIPT_NAME"
        cd scripts/demo/
        python3 "$SCRIPT_NAME"
        ;;
    "utility")
        echo "🛠️ Running utility: $SCRIPT_NAME"
        cd scripts/utilities/
        ./"$SCRIPT_NAME"
        ;;
    *)
        echo "Usage: $0 [deploy|test|demo|utility] [script_name]"
        echo ""
        echo "Examples:"
        echo "  $0 deploy deploy.sh"
        echo "  $0 test final_system_test.py"
        echo "  $0 demo demo_4_questions.py"
        echo "  $0 utility cleanup_scripts.sh"
        ;;
esac
EOF

chmod +x run_organized.sh

echo "✅ Path references updated!"
echo "📝 Created deploy_organized.sh for easy deployment"
echo "📝 Created run_organized.sh for organized script execution"
