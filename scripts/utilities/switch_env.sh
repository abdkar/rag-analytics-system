#!/bin/bash
# Environment Configuration Switcher

set -e

ENVS_DIR="config/environments"

usage() {
    echo "Usage: $0 [development|production|template]"
    echo ""
    echo "Available environments:"
    echo "  development  - Development configuration"
    echo "  production   - Production configuration" 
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
    python3 check_api_keys.py | head -10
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
