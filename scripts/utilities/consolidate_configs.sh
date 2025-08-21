#!/bin/bash
# API Key Consolidation Script
# Consolidates actual API keys from .env into production config

set -e

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

print_success() { echo -e "${GREEN}✅ $1${NC}"; }
print_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
print_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }
print_error() { echo -e "${RED}❌ $1${NC}"; }
print_action() { echo -e "${YELLOW}🔧 $1${NC}"; }

echo "🔑 API KEY CONSOLIDATION & FINAL ORGANIZATION"
echo "============================================="

# Function to consolidate API keys
consolidate_api_keys() {
    print_info "Consolidating actual API keys from .env to production config..."
    
    if [ ! -f ".env" ]; then
        print_warning "No .env file found to extract API keys from"
        return
    fi
    
    # Extract actual API keys from current .env
    CURRENT_GEMINI=$(grep "GEMINI_API_KEY=" .env | cut -d'=' -f2)
    CURRENT_NGROK=$(grep "NGROK_AUTHTOKEN=" .env | cut -d'=' -f2)
    
    print_action "Found API keys in .env:"
    echo "  Gemini: ${CURRENT_GEMINI:0:12}...${CURRENT_GEMINI: -4}"
    echo "  Ngrok: ${CURRENT_NGROK:0:12}...${CURRENT_NGROK: -4}"
    
    # Update production config with actual keys
    if [ -f "config/environments/.env.production" ]; then
        if [ "$CURRENT_GEMINI" != "your_gemini_api_key_here" ] && [ -n "$CURRENT_GEMINI" ]; then
            sed -i "s/GEMINI_API_KEY=.*/GEMINI_API_KEY=$CURRENT_GEMINI/" config/environments/.env.production
            print_success "Updated .env.production with actual Gemini API key"
        fi
        
        if [ "$CURRENT_NGROK" != "your_ngrok_authtoken_here" ] && [ -n "$CURRENT_NGROK" ]; then
            sed -i "s/NGROK_AUTHTOKEN=.*/NGROK_AUTHTOKEN=$CURRENT_NGROK/" config/environments/.env.production
            print_success "Updated .env.production with actual ngrok token"
        fi
    else
        print_error "config/environments/.env.production not found!"
    fi
}

# Function to verify environment files have proper content
verify_env_files() {
    print_info "Verifying environment files..."
    
    # Check production file has actual keys
    if grep -q "your_gemini_api_key_here\|your_ngrok_authtoken_here" config/environments/.env.production; then
        print_warning "Production config still contains placeholder values"
    else
        print_success "Production config contains actual API keys"
    fi
    
    # Check development file exists
    if [ -f "config/environments/.env.development" ]; then
        print_success "Development config exists"
    else
        print_action "Creating development config from template..."
        if [ -f "config/environments/.env.template" ]; then
            cp config/environments/.env.template config/environments/.env.development
            # Update development-specific settings
            sed -i 's/APP_ENV=development/APP_ENV=development/' config/environments/.env.development
            sed -i 's/DEBUG=true/DEBUG=true/' config/environments/.env.development
            print_success "Created development config"
        fi
    fi
}

# Function to update deployment scripts
update_deployment_scripts() {
    print_info "Updating deployment script references..."
    
    # Fix deploy-dev.sh to reference template correctly
    if [ -f "deploy-dev.sh" ]; then
        if grep -q ".env.template" deploy-dev.sh; then
            sed -i 's|\.env\.template|config/environments/.env.template|g' deploy-dev.sh
            print_success "Updated deploy-dev.sh to use correct template path"
        fi
    fi
    
    # Fix deploy.sh if needed
    if [ -f "deploy.sh" ]; then
        if grep -q ".env.template" deploy.sh; then
            sed -i 's|\.env\.template|config/environments/.env.template|g' deploy.sh
            print_success "Updated deploy.sh to use correct template path"
        fi
    fi
}

# Function to create comprehensive environment switcher
enhance_env_switcher() {
    print_info "Enhancing environment switcher..."
    
    if [ ! -f "switch_env.sh" ]; then
        print_action "Creating switch_env.sh..."
        
        cat > switch_env.sh << 'EOF'
#!/bin/bash
# Environment Configuration Switcher

set -e

ENVS_DIR="config/environments"

usage() {
    echo "Usage: $0 [development|production|template]"
    echo ""
    echo "Available environments:"
    echo "  development  - Development configuration"
    echo "  production   - Production configuration (with actual API keys)" 
    echo "  template     - Clean template (reset to defaults)"
    echo ""
    echo "Current environment:"
    if [ -f ".env" ]; then
        if grep -q "APP_ENV=development" .env 2>/dev/null; then
            echo "  ✅ Development"
        elif grep -q "APP_ENV=production" .env 2>/dev/null; then
            echo "  ✅ Production"
        else
            echo "  ⚠️  Custom/Unknown"
        fi
    else
        echo "  ❌ No .env file found"
    fi
}

switch_env() {
    local env=$1
    local source_file="$ENVS_DIR/.env.$env"
    
    if [ "$env" = "template" ]; then
        source_file="$ENVS_DIR/.env.template"
    fi
    
    if [ ! -f "$source_file" ]; then
        echo "❌ Environment file not found: $source_file"
        exit 1
    fi
    
    # Backup current .env if it exists
    if [ -f ".env" ]; then
        cp .env .env.backup
        echo "📋 Backed up current .env to .env.backup"
    fi
    
    # Copy new environment
    cp "$source_file" .env
    echo "✅ Switched to $env environment"
    
    # Show status
    echo ""
    python3 check_api_keys.py 2>/dev/null | head -10 || echo "Run: python3 check_api_keys.py"
}

case "${1:-}" in
    "development"|"dev")
        switch_env "development"
        ;;
    "production"|"prod")
        switch_env "production"
        ;;
    "template"|"reset")
        switch_env "template"
        ;;
    "")
        usage
        ;;
    *)
        echo "❌ Unknown environment: $1"
        usage
        exit 1
        ;;
esac
EOF

        chmod +x switch_env.sh
        print_success "Created enhanced switch_env.sh"
    else
        print_success "switch_env.sh already exists"
    fi
}

# Function to create production deployment validation
create_deployment_validation() {
    print_info "Creating deployment validation script..."
    
    cat > validate_api_keys.sh << 'EOF'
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
EOF

    chmod +x validate_api_keys.sh
    print_success "Created validate_api_keys.sh"
}

# Function to display final organization summary
display_summary() {
    echo ""
    print_success "🎉 FINAL CONFIGURATION ORGANIZATION COMPLETE!"
    echo "=============================================="
    echo ""
    echo "📁 Configuration Structure:"
    echo "   ├── .env (current active - contains actual API keys)"
    echo "   ├── config/environments/"
    echo "   │   ├── .env.template (clean template)"
    echo "   │   ├── .env.development (dev settings)"
    echo "   │   └── .env.production (production with actual keys)"
    echo "   └── config/docker/ (Docker configurations)"
    echo ""
    echo "🔑 API Key Status:"
    python3 check_api_keys.py 2>/dev/null | grep -E "(GEMINI|NGROK)" || echo "   Run: python3 check_api_keys.py"
    echo ""
    echo "🛠️  Available Commands:"
    echo "   ./switch_env.sh production     # Switch to production"
    echo "   ./switch_env.sh development    # Switch to development"
    echo "   ./validate_api_keys.sh         # Validate before deploy"
    echo "   python3 check_api_keys.py     # Check current status"
    echo ""
    echo "🚀 Ready for deployment:"
    echo "   ./deploy.sh                    # Production deployment"
    echo "   ./deploy-dev.sh               # Development deployment"
    echo ""
    print_info "The system now has properly organized configurations with actual API keys!"
}

# Main execution
main() {
    echo ""
    
    # Step 1: Consolidate actual API keys
    consolidate_api_keys
    echo ""
    
    # Step 2: Verify environment files
    verify_env_files
    echo ""
    
    # Step 3: Update deployment scripts
    update_deployment_scripts
    echo ""
    
    # Step 4: Enhance environment switcher
    enhance_env_switcher
    echo ""
    
    # Step 5: Create validation tools
    create_deployment_validation
    echo ""
    
    # Step 6: Display summary
    display_summary
}

# Run main
main
