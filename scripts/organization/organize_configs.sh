#!/bin/bash
# Configuration Files Organization Script

set -e

echo "⚙️  CONFIGURATION FILES ORGANIZATION"
echo "========================================="

# Color codes
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

print_success() { echo -e "${GREEN}✅ $1${NC}"; }
print_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
print_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }
print_error() { echo -e "${RED}❌ $1${NC}"; }

# Create config directory
print_info "Creating configuration directory structure..."
mkdir -p config/environments
mkdir -p config/docker

print_success "Created config/ directory structure"

# Function to analyze file usage
analyze_file_usage() {
    local file=$1
    local usage_count=0
    
    # Check if file is referenced in any scripts or code
    if grep -r "$file" *.py *.sh *.yml src/ scripts/ tests/ 2>/dev/null >/dev/null; then
        usage_count=1
    fi
    
    echo $usage_count
}

# Function to check if .env files are duplicates
check_env_duplicates() {
    print_info "Analyzing .env files for duplicates and usage..."
    
    # Current .env is the active one
    print_success "Active: .env (currently in use)"
    
    # Check .env.example vs .env.template
    if [ -f ".env.example" ] && [ -f ".env.template" ]; then
        if cmp -s ".env.example" ".env.template"; then
            print_warning "Found duplicate: .env.example and .env.template are identical"
            echo "  Action: Will keep .env.template, move .env.example to old_ver/"
            return 1
        else
            print_info ".env.example and .env.template are different"
            # Check content similarity
            example_lines=$(wc -l < .env.example)
            template_lines=$(wc -l < .env.template)
            
            if [ $template_lines -gt $example_lines ]; then
                print_info ".env.template is more comprehensive ($template_lines lines vs $example_lines lines)"
                echo "  Action: Will keep .env.template, move .env.example to old_ver/"
                return 1
            fi
        fi
    fi
    
    return 0
}

# Function to organize .env files
organize_env_files() {
    print_info "Organizing .env files..."
    
    # Keep the current .env in root (it's active)
    print_success "Keeping .env in root (active configuration)"
    
    # Check for duplicates and move accordingly
    if ! check_env_duplicates; then
        if [ -f ".env.example" ]; then
            mv ".env.example" "old_ver/"
            print_success "Moved duplicate .env.example to old_ver/"
        fi
    fi
    
    # Move environment-specific configs to config/environments/
    if [ -f ".env.development" ]; then
        mv ".env.development" "config/environments/"
        print_success "Moved .env.development to config/environments/"
    fi
    
    if [ -f ".env.production" ]; then
        mv ".env.production" "config/environments/"
        print_success "Moved .env.production to config/environments/"
    fi
    
    # Keep .env.template in config/environments/ as the master template
    if [ -f ".env.template" ]; then
        mv ".env.template" "config/environments/"
        print_success "Moved .env.template to config/environments/"
    fi
}

# Function to organize Docker files
organize_docker_files() {
    print_info "Organizing Docker files..."
    
    # Check which Dockerfile is actually used
    if grep -q "dockerfile: Dockerfile" docker-compose*.yml 2>/dev/null; then
        print_success "Keeping Dockerfile in root (referenced in docker-compose.yml)"
        
        # Move optimized Dockerfile to config/docker/
        if [ -f "Dockerfile.optimized" ]; then
            mv "Dockerfile.optimized" "config/docker/"
            print_success "Moved Dockerfile.optimized to config/docker/"
        fi
    else
        print_warning "No docker-compose reference found for Dockerfile"
    fi
    
    # Move docker-compose dev override to config/docker/
    if [ -f "docker-compose.dev.yml" ]; then
        mv "docker-compose.dev.yml" "config/docker/"
        print_success "Moved docker-compose.dev.yml to config/docker/"
    fi
    
    # Keep main docker-compose.yml in root (it's the primary one)
    print_success "Keeping docker-compose.yml in root (primary compose file)"
}

# Function to check for unused configuration files
check_unused_configs() {
    print_info "Checking for unused configuration files..."
    
    # Files that might be unused
    POTENTIAL_UNUSED=(
        "*.bak"
        "*.old"
        "*.backup"
        "*~"
    )
    
    for pattern in "${POTENTIAL_UNUSED[@]}"; do
        if ls $pattern 1> /dev/null 2>&1; then
            print_warning "Found potential backup files: $pattern"
            for file in $pattern; do
                if [ -f "$file" ]; then
                    mv "$file" "old_ver/"
                    print_success "Moved $file to old_ver/"
                fi
            done
        fi
    done
}

# Function to create configuration documentation
create_config_documentation() {
    print_info "Creating configuration documentation..."
    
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
│   └── .env.production        # Production settings
└── docker/                    # Docker-specific configurations
    ├── Dockerfile.optimized   # Multi-stage optimized build
    └── docker-compose.dev.yml # Development overrides
```

## Usage

### Environment Configuration
1. **Development**: Copy `environments/.env.template` to root as `.env`
2. **Production**: Copy `environments/.env.production` to root as `.env`
3. **Custom**: Create your own based on the template

### Docker Deployment
- **Standard**: Use root `Dockerfile` and `docker-compose.yml`
- **Development**: Use `docker/docker-compose.dev.yml` as override
- **Optimized**: Use `docker/Dockerfile.optimized` for production builds

## Active Configuration
- **Root `.env`**: Currently active environment configuration
- **Root `Dockerfile`**: Standard Docker build
- **Root `docker-compose.yml`**: Primary orchestration

## Commands

```bash
# Switch to development
cp config/environments/.env.development .env

# Switch to production  
cp config/environments/.env.production .env

# Development Docker deployment
docker-compose -f docker-compose.yml -f config/docker/docker-compose.dev.yml up

# Check current configuration
python3 check_api_keys.py
```
EOF

    print_success "Created config/README.md documentation"
}

# Function to update scripts to use new paths
update_script_references() {
    print_info "Updating script references to new config paths..."
    
    # Update check_api_keys.py to handle new structure
    if grep -q ".env.example" check_api_keys.py; then
        sed -i 's|\.env\.example|config/environments/.env.template|g' check_api_keys.py
        print_success "Updated check_api_keys.py to use config/environments/.env.template"
    fi
    
    # Update any deployment scripts that reference .env files
    for script in deploy*.sh scripts/deploy*.sh; do
        if [ -f "$script" ]; then
            if grep -q ".env.development\|.env.production" "$script"; then
                sed -i 's|\.env\.development|config/environments/.env.development|g' "$script"
                sed -i 's|\.env\.production|config/environments/.env.production|g' "$script"
                print_success "Updated $script with new config paths"
            fi
        fi
    done
}

# Function to create environment switcher script
create_env_switcher() {
    print_info "Creating environment switcher script..."
    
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
EOF

    chmod +x switch_env.sh
    print_success "Created switch_env.sh environment switcher"
}

# Main execution
main() {
    echo ""
    print_info "Starting configuration files organization..."
    echo ""
    
    # Step 1: Organize .env files
    organize_env_files
    echo ""
    
    # Step 2: Organize Docker files
    organize_docker_files
    echo ""
    
    # Step 3: Check for unused configs
    check_unused_configs
    echo ""
    
    # Step 4: Create documentation
    create_config_documentation
    echo ""
    
    # Step 5: Update script references
    update_script_references
    echo ""
    
    # Step 6: Create environment switcher
    create_env_switcher
    echo ""
    
    print_success "Configuration organization completed!"
    echo "======================================"
    print_info "Summary of changes:"
    echo ""
    echo "📁 Created config/ directory structure:"
    echo "   ├── config/environments/ (.env files)"
    echo "   └── config/docker/ (Docker configurations)"
    echo ""
    echo "📋 Kept in root (active files):"
    echo "   ├── .env (current active configuration)"
    echo "   ├── Dockerfile (referenced by docker-compose)"
    echo "   └── docker-compose.yml (primary orchestration)"
    echo ""
    echo "🔧 New tools available:"
    echo "   ├── switch_env.sh (switch between environments)"
    echo "   └── config/README.md (configuration documentation)"
    echo ""
    print_info "Usage examples:"
    echo "   ./switch_env.sh development    # Switch to dev config"
    echo "   ./switch_env.sh production     # Switch to prod config"
    echo "   cat config/README.md           # View documentation"
}

main
