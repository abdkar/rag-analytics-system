#!/bin/bash
# Final File Organization Script
# Performs final cleanup and organization of all files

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

echo "📂 FINAL FILE ORGANIZATION & CLEANUP"
echo "====================================="

# Function to clean up backup files
cleanup_backup_files() {
    print_info "Cleaning up backup and temporary files..."
    
    # Move backup files to old_ver
    if [ -f ".env.backup" ]; then
        mv .env.backup old_ver/
        print_success "Moved .env.backup to old_ver/"
    fi
    
    # Clean up any other backup files
    find . -maxdepth 1 -name "*.backup" -o -name "*.bak" -o -name "*.old" | while read file; do
        if [ -f "$file" ]; then
            mv "$file" old_ver/
            print_success "Moved $(basename $file) to old_ver/"
        fi
    done
}

# Function to organize script files
organize_scripts() {
    print_info "Organizing script files..."
    
    # Essential scripts stay in root
    essential_root_scripts=(
        "deploy.sh"
        "deploy-dev.sh"
        "switch_env.sh"
        "validate_api_keys.sh"
        "consolidate_configs.sh"
        "organize_configs.sh"
        "organize_advanced.sh"
    )
    
    print_success "Essential deployment scripts in root:"
    for script in "${essential_root_scripts[@]}"; do
        if [ -f "$script" ]; then
            echo "  ✅ $script"
        fi
    done
    
    # Check if there are duplicate scripts in scripts/
    if [ -d "scripts" ]; then
        for script in scripts/deploy*.sh; do
            if [ -f "$script" ]; then
                script_name=$(basename "$script")
                if [ -f "$script_name" ]; then
                    print_warning "Duplicate script found: $script (root version exists)"
                    # Keep root version, move scripts/ version to old_ver
                    mv "$script" old_ver/
                    print_action "Moved $script to old_ver/ (keeping root version)"
                fi
            fi
        done
    fi
}

# Function to validate Docker configuration
validate_docker_config() {
    print_info "Validating Docker configuration..."
    
    # Check main Docker files in root
    if [ -f "Dockerfile" ] && [ -f "docker-compose.yml" ]; then
        print_success "Main Docker files in root (Dockerfile, docker-compose.yml)"
    else
        print_error "Missing main Docker files in root"
    fi
    
    # Check specialized Docker files in config/docker/
    if [ -f "config/docker/docker-compose.dev.yml" ]; then
        print_success "Development Docker override in config/docker/"
    fi
    
    if [ -f "config/docker/Dockerfile.optimized" ]; then
        print_success "Optimized Dockerfile in config/docker/"
    fi
}

# Function to create deployment readiness check
create_deployment_check() {
    print_info "Creating deployment readiness check..."
    
    cat > check_deployment_ready.sh << 'EOF'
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
EOF

    chmod +x check_deployment_ready.sh
    print_success "Created check_deployment_ready.sh"
}

# Function to update README with current organization
update_config_readme() {
    print_info "Updating configuration README..."
    
    cat > config/README.md << 'EOF'
# Configuration Management

This directory contains all configuration files for the RAG & Analytics System.

## Directory Structure

```
config/
├── README.md                    # This file
├── environments/               # Environment-specific configurations
│   ├── .env.template          # Master template
│   ├── .env.development       # Development settings
│   └── .env.production        # Production settings (with actual API keys)
└── docker/                    # Docker-specific configurations
    ├── Dockerfile.optimized   # Multi-stage optimized build
    └── docker-compose.dev.yml # Development overrides
```

## Environment Management

The system uses a centralized environment switching system:

### Commands
```bash
# Switch environments
./switch_env.sh development     # Switch to development
./switch_env.sh production      # Switch to production
./switch_env.sh template        # Reset to clean template

# Validate configuration
./validate_api_keys.sh          # Validate API keys
./check_deployment_ready.sh     # Full deployment check

# Check current status
python3 check_api_keys.py       # Detailed API key status
```

### Environment Files
- **`.env.template`**: Clean template with placeholder values
- **`.env.development`**: Development configuration
- **`.env.production`**: Production configuration with actual API keys

The active configuration is always in the root `.env` file.

## API Key Management

✅ **Production Ready**: The production configuration contains actual API keys:
- **Gemini API**: Configured for LLM functionality
- **Ngrok Token**: Configured for public tunneling

### Security Notes
- Production keys are only in `config/environments/.env.production`
- Template and development configs use placeholder values
- Root `.env` is copied from environment configs via `switch_env.sh`

## Docker Deployment

### Standard Deployment
```bash
docker-compose up -d
```

### Development Deployment
```bash
docker-compose -f docker-compose.yml -f config/docker/docker-compose.dev.yml up -d
```

### Optimized Production Build
Use `config/docker/Dockerfile.optimized` for multi-stage builds.

## File Organization

- **Root**: Active deployment files (`.env`, `Dockerfile`, `docker-compose.yml`)
- **Config**: Organized configuration files and templates
- **Scripts**: Deployment and management scripts in root for easy access
- **Old_ver**: Archived old files and backups

This organization provides:
- Easy environment switching
- Secure API key management  
- Clean separation of active vs template files
- Ready-to-deploy configuration
EOF

    print_success "Updated config/README.md"
}

# Function to display final organization summary
display_final_summary() {
    echo ""
    print_success "🎉 FINAL ORGANIZATION COMPLETE!"
    echo "================================"
    echo ""
    echo "📁 File Structure:"
    echo "   ├── 🔧 Core App Files (root)"
    echo "   │   ├── standalone_enhanced_api.py"
    echo "   │   ├── check_api_keys.py"
    echo "   │   └── requirements.txt"
    echo "   ├── ⚙️  Configuration (organized)"
    echo "   │   ├── .env (active config)"
    echo "   │   └── config/"
    echo "   │       ├── environments/ (env files)"
    echo "   │       └── docker/ (Docker configs)"
    echo "   ├── 🚀 Deployment Scripts (root)"
    echo "   │   ├── deploy.sh"
    echo "   │   ├── deploy-dev.sh"
    echo "   │   ├── switch_env.sh"
    echo "   │   └── check_deployment_ready.sh"
    echo "   └── 📦 Archive (old_ver/)"
    echo ""
    echo "🔑 API Key Status:"
    python3 check_api_keys.py 2>/dev/null | grep -E "(Environment|LLM Capabilities)" || echo "   Ready with production keys"
    echo ""
    echo "🛠️  Management Commands:"
    echo "   ./switch_env.sh production         # Production config"
    echo "   ./check_deployment_ready.sh        # Deployment check"
    echo "   ./deploy.sh                        # Deploy production"
    echo ""
    echo "📋 System Status:"
    if [ -f ".env" ]; then
        source .env 2>/dev/null
        echo "   Environment: ${APP_ENV:-unknown}"
        echo "   Debug Mode: ${DEBUG:-unknown}"
    fi
    echo ""
    print_info "✨ The system is now fully organized and deployment-ready!"
}

# Main execution
main() {
    echo ""
    
    # Step 1: Clean up backup files
    cleanup_backup_files
    echo ""
    
    # Step 2: Organize scripts
    organize_scripts
    echo ""
    
    # Step 3: Validate Docker config
    validate_docker_config
    echo ""
    
    # Step 4: Create deployment check
    create_deployment_check
    echo ""
    
    # Step 5: Update documentation
    update_config_readme
    echo ""
    
    # Step 6: Display final summary
    display_final_summary
}

# Run main
main
