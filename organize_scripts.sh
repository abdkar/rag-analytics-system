#!/bin/bash
# Script Organization Tool
# Organizes shell scripts into logical folders while keeping essentials accessible

set -e

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_success() { echo -e "${GREEN}✅ $1${NC}"; }
print_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }
print_action() { echo -e "${YELLOW}🔧 $1${NC}"; }

echo "📂 SCRIPT ORGANIZATION TOOL"
echo "==========================="

# Create organized script directories
create_script_directories() {
    print_info "Creating organized script directories..."
    
    mkdir -p scripts/deployment
    mkdir -p scripts/validation
    mkdir -p scripts/organization
    mkdir -p scripts/testing
    mkdir -p scripts/utilities
    
    print_success "Created script organization directories"
}

# Function to organize scripts by category
organize_scripts() {
    print_info "Organizing scripts by category..."
    
    # ESSENTIAL DEPLOYMENT (keep in root for easy access)
    essential_root=(
        "deploy.sh"
        "deploy-dev.sh"
        "switch_env.sh"
    )
    
    print_action "Keeping essential deployment scripts in root:"
    for script in "${essential_root[@]}"; do
        if [ -f "$script" ]; then
            echo "  ✅ $script (staying in root)"
        fi
    done
    
    # VALIDATION SCRIPTS (move to scripts/validation/)
    validation_scripts=(
        "check_deployment_ready.sh"
        "validate_api_keys.sh"
        "final_validation.sh"
        "validate_docker_deployment.sh"
    )
    
    print_action "Moving validation scripts to scripts/validation/:"
    for script in "${validation_scripts[@]}"; do
        if [ -f "$script" ]; then
            mv "$script" scripts/validation/
            print_success "Moved $script to scripts/validation/"
        fi
    done
    
    # TESTING SCRIPTS (move to scripts/testing/)
    testing_scripts=(
        "final_test_report.sh"
        "analyze_scripts.sh"
    )
    
    print_action "Moving testing scripts to scripts/testing/:"
    for script in "${testing_scripts[@]}"; do
        if [ -f "$script" ]; then
            mv "$script" scripts/testing/
            print_success "Moved $script to scripts/testing/"
        fi
    done
    
    # ORGANIZATION SCRIPTS (move to scripts/organization/ - these are done but kept for reference)
    organization_scripts=(
        "consolidate_configs.sh"
        "organize_configs.sh"
        "organize_advanced.sh"
        "organize_final.sh"
        "cleanup_scripts.sh"
        "manage_files.sh"
    )
    
    print_action "Moving organization scripts to scripts/organization/:"
    for script in "${organization_scripts[@]}"; do
        if [ -f "$script" ]; then
            mv "$script" scripts/organization/
            print_success "Moved $script to scripts/organization/"
        fi
    done
    
    # UTILITY SCRIPTS (move to scripts/utilities/)
    utility_scripts=(
        "start_ngrok_simple.sh"
    )
    
    print_action "Moving utility scripts to scripts/utilities/:"
    for script in "${utility_scripts[@]}"; do
        if [ -f "$script" ]; then
            mv "$script" scripts/utilities/
            print_success "Moved $script to scripts/utilities/"
        fi
    done
    
    # Handle duplicates in scripts/ subdirectory
    print_action "Checking for duplicates in scripts/ subdirectory..."
    
    # If there are duplicates in scripts/, move them to appropriate organized folders
    if [ -f "scripts/start_ngrok_simple.sh" ] && [ -f "scripts/utilities/start_ngrok_simple.sh" ]; then
        rm scripts/start_ngrok_simple.sh
        print_success "Removed duplicate scripts/start_ngrok_simple.sh"
    fi
    
    if [ -f "scripts/validate_docker_deployment.sh" ]; then
        mv scripts/validate_docker_deployment.sh scripts/validation/
        print_success "Moved scripts/validate_docker_deployment.sh to scripts/validation/"
    fi
    
    if [ -f "scripts/manage_files.sh" ]; then
        mv scripts/manage_files.sh scripts/organization/
        print_success "Moved scripts/manage_files.sh to scripts/organization/"
    fi
}

# Create convenience script for accessing organized scripts
create_script_helper() {
    print_info "Creating script access helper..."
    
    cat > run_script.sh << 'EOF'
#!/bin/bash
# Script Access Helper
# Easy access to organized scripts

usage() {
    echo "Usage: ./run_script.sh <category> <script_name>"
    echo ""
    echo "Categories:"
    echo "  validation   - Validation and checking scripts"
    echo "  testing      - Testing and analysis scripts"
    echo "  organization - File organization scripts (completed)"
    echo "  utilities    - Utility scripts"
    echo ""
    echo "Examples:"
    echo "  ./run_script.sh validation check_deployment_ready.sh"
    echo "  ./run_script.sh testing final_test_report.sh"
    echo "  ./run_script.sh utilities start_ngrok_simple.sh"
    echo ""
    echo "Available scripts:"
    echo ""
    echo "📋 Validation:"
    [ -d "scripts/validation" ] && ls scripts/validation/*.sh 2>/dev/null | sed 's|scripts/validation/||' | sed 's/^/  /' || echo "  (none)"
    echo ""
    echo "🧪 Testing:"
    [ -d "scripts/testing" ] && ls scripts/testing/*.sh 2>/dev/null | sed 's|scripts/testing/||' | sed 's/^/  /' || echo "  (none)"
    echo ""
    echo "⚙️  Organization:"
    [ -d "scripts/organization" ] && ls scripts/organization/*.sh 2>/dev/null | sed 's|scripts/organization/||' | sed 's/^/  /' || echo "  (none)"
    echo ""
    echo "🛠️  Utilities:"
    [ -d "scripts/utilities" ] && ls scripts/utilities/*.sh 2>/dev/null | sed 's|scripts/utilities/||' | sed 's/^/  /' || echo "  (none)"
}

if [ $# -eq 0 ]; then
    usage
    exit 0
fi

category=$1
script_name=$2

if [ -z "$script_name" ]; then
    echo "❌ Please specify a script name"
    usage
    exit 1
fi

script_path="scripts/$category/$script_name"

if [ -f "$script_path" ]; then
    echo "🔧 Running: $script_path"
    chmod +x "$script_path"
    ./"$script_path"
else
    echo "❌ Script not found: $script_path"
    echo ""
    usage
fi
EOF

    chmod +x run_script.sh
    print_success "Created run_script.sh helper"
}

# Create documentation for the organized structure
create_script_documentation() {
    print_info "Creating script organization documentation..."
    
    cat > scripts/README.md << 'EOF'
# Script Organization

This directory contains all shell scripts organized by function.

## Directory Structure

```
scripts/
├── README.md                    # This file
├── deployment/                  # Deployment scripts (see root for active ones)
├── validation/                  # Validation and checking scripts
├── testing/                     # Testing and analysis scripts
├── organization/                # File organization scripts (completed)
├── utilities/                   # Utility scripts
├── demo_4_questions.py          # Demo scripts
├── persona_comparison.py        # Persona comparison tools
└── start_with_env_ngrok.py     # Python utilities
```

## Quick Access

### Essential Scripts (In Root for Easy Access)
```bash
./deploy.sh                      # Production deployment
./deploy-dev.sh                  # Development deployment
./switch_env.sh                  # Environment switching
```

### Organized Scripts (Use Helper)
```bash
# Use the helper script for easy access
./run_script.sh validation check_deployment_ready.sh
./run_script.sh testing final_test_report.sh
./run_script.sh utilities start_ngrok_simple.sh

# Or access directly
./scripts/validation/validate_api_keys.sh
./scripts/testing/final_test_report.sh
```

## Script Categories

### 📋 Validation Scripts
- `check_deployment_ready.sh` - Full deployment readiness check
- `validate_api_keys.sh` - API key validation
- `validate_docker_deployment.sh` - Docker deployment validation
- `final_validation.sh` - Comprehensive system validation

### 🧪 Testing Scripts
- `final_test_report.sh` - System testing and reporting
- `analyze_scripts.sh` - Script analysis tools

### ⚙️ Organization Scripts (Completed)
- `consolidate_configs.sh` - API key consolidation
- `organize_configs.sh` - Configuration organization
- `organize_advanced.sh` - Advanced file organization
- `organize_final.sh` - Final organization steps
- `manage_files.sh` - File management utilities

### 🛠️ Utilities
- `start_ngrok_simple.sh` - Simple ngrok tunnel setup

## Usage Examples

```bash
# Check if system is ready for deployment
./run_script.sh validation check_deployment_ready.sh

# Run comprehensive tests
./run_script.sh testing final_test_report.sh

# Start ngrok tunnel
./run_script.sh utilities start_ngrok_simple.sh

# Validate API keys
./run_script.sh validation validate_api_keys.sh
```

## Note

The essential deployment scripts (`deploy.sh`, `deploy-dev.sh`, `switch_env.sh`) remain in the root directory for quick access, while all other scripts are organized here by function.
EOF

    print_success "Created scripts/README.md documentation"
}

# Display organized structure
display_organized_structure() {
    echo ""
    print_success "🎉 SCRIPT ORGANIZATION COMPLETE!"
    echo "================================"
    echo ""
    echo "📁 Organized Structure:"
    echo "   ├── 🚀 Root (Essential - Easy Access)"
    echo "   │   ├── deploy.sh"
    echo "   │   ├── deploy-dev.sh"
    echo "   │   └── switch_env.sh"
    echo "   └── 📂 scripts/ (Organized by Function)"
    echo "       ├── validation/ (checking scripts)"
    echo "       ├── testing/ (testing scripts)"
    echo "       ├── organization/ (completed tasks)"
    echo "       └── utilities/ (utility scripts)"
    echo ""
    echo "🛠️  Quick Access:"
    echo "   ./deploy.sh                                    # Deploy production"
    echo "   ./run_script.sh validation check_deployment_ready.sh  # Check readiness"
    echo "   ./run_script.sh testing final_test_report.sh   # Run tests"
    echo "   ./run_script.sh utilities start_ngrok_simple.sh # Start tunnel"
    echo ""
    echo "📚 Documentation:"
    echo "   cat scripts/README.md                          # View organization guide"
    echo "   ./run_script.sh                                # See all available scripts"
    echo ""
    print_info "✨ All scripts are preserved and organized by function!"
}

# Main execution
main() {
    echo ""
    
    # Create directories
    create_script_directories
    echo ""
    
    # Organize scripts
    organize_scripts
    echo ""
    
    # Create helper
    create_script_helper
    echo ""
    
    # Create documentation
    create_script_documentation
    echo ""
    
    # Display results
    display_organized_structure
}

# Run main
main
