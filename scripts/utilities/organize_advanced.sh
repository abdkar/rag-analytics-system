#!/bin/bash
# Advanced File Organization and Cleanup Script

set -e

echo "🗂️  Advanced File Organization - RAG & Analytics System"
echo "======================================================="

# Color codes
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

print_action() { echo -e "${GREEN}✅ $1${NC}"; }
print_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
print_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }
print_error() { echo -e "${RED}❌ $1${NC}"; }

# Function to identify old/duplicate files
identify_old_files() {
    print_info "Identifying old and duplicate files..."
    
    # Files that are clearly old versions or duplicates
    OLD_FILES=(
        "run_local.py"                      # Replaced by standalone_enhanced_api.py
        "ORGANIZATION_COMPLETE.md"          # Replaced by COMPLETE_DEPLOYMENT_PACKAGE.md
        "DOCKER_DEPLOYMENT_GUIDE.md"       # Replaced by comprehensive docs
        "TERMINAL_ISSUE_RESOLVED.md"       # Old documentation
        "HALLUCINATION_PREVENTION_ANALYSIS.md"  # Moved to docs/
        "4_QUESTIONS_RESULTS.md"           # Old test results
        "README.md"                        # Basic readme, replaced by complete package
    )
    
    # Files in wrong locations that should be moved
    MISPLACED_FILES=(
        "persona_comparison.py:scripts/"
        "start_with_env_ngrok.py:scripts/"
    )
    
    # Duplicate files in docker/ that are copies
    DOCKER_DUPLICATES=(
        "docker/Dockerfile"
        "docker/docker-compose.yml"
    )
    
    echo "Found files to organize:"
    for file in "${OLD_FILES[@]}"; do
        if [ -f "$file" ]; then
            echo "  📁 Old: $file"
        fi
    done
}

# Function to move old files
move_old_files() {
    print_info "Moving old files to old_ver/..."
    
    OLD_FILES=(
        "run_local.py"
        "ORGANIZATION_COMPLETE.md"
        "DOCKER_DEPLOYMENT_GUIDE.md"
        "TERMINAL_ISSUE_RESOLVED.md"
        "HALLUCINATION_PREVENTION_ANALYSIS.md"
        "4_QUESTIONS_RESULTS.md"
        "README.md"
    )
    
    for file in "${OLD_FILES[@]}"; do
        if [ -f "$file" ]; then
            mv "$file" "old_ver/"
            print_action "Moved $file to old_ver/"
        fi
    done
}

# Function to organize misplaced files
organize_misplaced_files() {
    print_info "Organizing misplaced files..."
    
    # Move persona comparison to scripts if not there
    if [ -f "persona_comparison.py" ] && [ ! -f "scripts/persona_comparison.py" ]; then
        mv "persona_comparison.py" "scripts/"
        print_action "Moved persona_comparison.py to scripts/"
    fi
    
    # Move start_with_env_ngrok to scripts if not there
    if [ -f "start_with_env_ngrok.py" ] && [ ! -f "scripts/start_with_env_ngrok.py" ]; then
        mv "start_with_env_ngrok.py" "scripts/"
        print_action "Moved start_with_env_ngrok.py to scripts/"
    fi
}

# Function to clean up duplicate files
clean_duplicates() {
    print_info "Cleaning up duplicate files..."
    
    # Remove duplicate Docker files (keep originals in root)
    if [ -f "docker/Dockerfile" ] && [ -f "Dockerfile" ]; then
        rm "docker/Dockerfile"
        print_action "Removed duplicate docker/Dockerfile"
    fi
    
    if [ -f "docker/docker-compose.yml" ] && [ -f "docker-compose.yml" ]; then
        rm "docker/docker-compose.yml"
        print_action "Removed duplicate docker/docker-compose.yml"
    fi
}

# Function to create essential files list
create_essential_files_list() {
    print_info "Creating essential files inventory..."
    
    cat > ESSENTIAL_FILES.md << EOF
# Essential Files - RAG & Analytics System

Generated on: $(date)

## Core Application Files (Keep)
- \`standalone_enhanced_api.py\` - Main FastAPI application
- \`check_api_keys.py\` - Configuration validator
- \`requirements.txt\` - Python dependencies

## Configuration Files (Keep)
- \`.env\` - Current environment configuration
- \`.env.template\` - Template for new environments
- \`.env.development\` - Development settings
- \`.env.production\` - Production settings

## Docker & Deployment (Keep)
- \`Dockerfile\` - Production container
- \`Dockerfile.optimized\` - Multi-stage optimized build
- \`docker-compose.yml\` - Main orchestration
- \`docker-compose.dev.yml\` - Development overrides

## Deployment Scripts (Keep)
- \`deploy.sh\` - Production deployment
- \`deploy-dev.sh\` - Development deployment
- \`manage_files.sh\` - File organization
- \`validate_docker_deployment.sh\` - Testing
- \`start_ngrok_simple.sh\` - Ngrok tunnel

## Source Code (Keep)
- \`src/config.py\` - Environment configuration
- \`src/data_stores/enhanced_data_manager.py\` - Main coordinator
- \`src/data_stores/simple_rag_processor.py\` - RAG processor
- \`src/data_stores/simple_analytics_processor.py\` - Analytics processor
- \`src/data_stores/analytical_store.py\` - Data store

## Data Files (Keep)
- \`data/products.csv\` - Sample structured data
- \`data/rules.md\` - Sample unstructured data

## Tests (Keep)
- \`tests/final_system_test.py\` - System validation
- \`tests/test_persona_styling.py\` - Persona testing
- \`tests/test_hallucination_prevention.py\` - Anti-hallucination testing

## Scripts (Keep)
- \`scripts/demo_4_questions.py\` - Demo script
- \`scripts/persona_comparison.py\` - Persona comparison

## Documentation (Keep)
- \`COMPLETE_DEPLOYMENT_PACKAGE.md\` - Main documentation
- \`FILE_INVENTORY.md\` - File structure
- \`docs/\` - Comprehensive documentation

## Configuration (Keep)
- \`docker/redis.conf\` - Redis configuration
- \`docker/prometheus.yml\` - Monitoring configuration

EOF

    print_action "Created ESSENTIAL_FILES.md"
}

# Function to update .env.production with actual values
update_production_config() {
    print_info "Updating production configuration..."
    
    if [ -f ".env" ] && [ -f ".env.production" ]; then
        # Extract actual values from current .env
        GEMINI_KEY=$(grep "GEMINI_API_KEY=" .env | cut -d'=' -f2)
        NGROK_TOKEN=$(grep "NGROK_AUTHTOKEN=" .env | cut -d'=' -f2)
        
        if [ "$GEMINI_KEY" != "your_gemini_api_key_here" ] && [ -n "$GEMINI_KEY" ]; then
            sed -i "s/GEMINI_API_KEY=your_gemini_api_key_here/GEMINI_API_KEY=$GEMINI_KEY/" .env.production
            print_action "Updated .env.production with actual Gemini API key"
        fi
        
        if [ "$NGROK_TOKEN" != "your_ngrok_authtoken_here" ] && [ -n "$NGROK_TOKEN" ]; then
            sed -i "s/NGROK_AUTHTOKEN=your_ngrok_authtoken_here/NGROK_AUTHTOKEN=$NGROK_TOKEN/" .env.production
            print_action "Updated .env.production with actual ngrok token"
        fi
    fi
}

# Function to validate essential files
validate_essential_files() {
    print_info "Validating essential files..."
    
    ESSENTIAL_FILES=(
        "standalone_enhanced_api.py"
        "check_api_keys.py"
        "requirements.txt"
        "Dockerfile"
        "docker-compose.yml"
        "deploy.sh"
        "src/config.py"
        "src/data_stores/enhanced_data_manager.py"
        "data/products.csv"
        "data/rules.md"
        ".env.template"
    )
    
    missing_files=()
    for file in "${ESSENTIAL_FILES[@]}"; do
        if [ -f "$file" ]; then
            print_action "Essential file present: $file"
        else
            print_error "Missing essential file: $file"
            missing_files+=("$file")
        fi
    done
    
    if [ ${#missing_files[@]} -eq 0 ]; then
        print_action "All essential files are present"
        return 0
    else
        print_error "Missing ${#missing_files[@]} essential files"
        return 1
    fi
}

# Function to create clean directory structure report
create_final_structure_report() {
    print_info "Creating final directory structure report..."
    
    cat > FINAL_DIRECTORY_STRUCTURE.md << EOF
# Final Directory Structure - RAG & Analytics System

Generated on: $(date)

## Organized Structure
\`\`\`
APP/
├── 🚀 Core Application
│   ├── standalone_enhanced_api.py     # Main FastAPI app
│   ├── check_api_keys.py              # Config validator
│   └── requirements.txt               # Dependencies
│
├── ⚙️  Configuration
│   ├── .env                           # Current config
│   ├── .env.template                  # Template
│   ├── .env.development               # Dev config
│   └── .env.production                # Prod config
│
├── 🐳 Docker & Deployment
│   ├── Dockerfile                     # Production
│   ├── Dockerfile.optimized           # Optimized
│   ├── docker-compose.yml             # Main
│   ├── docker-compose.dev.yml         # Dev
│   ├── deploy.sh                      # Production deploy
│   ├── deploy-dev.sh                  # Dev deploy
│   ├── manage_files.sh                # File management
│   ├── validate_docker_deployment.sh  # Testing
│   └── start_ngrok_simple.sh          # Tunnel
│
├── 🧠 Source Code
│   └── src/
│       ├── config.py                  # Environment config
│       └── data_stores/
│           ├── enhanced_data_manager.py
│           ├── simple_rag_processor.py
│           ├── simple_analytics_processor.py
│           └── analytical_store.py
│
├── 📊 Data
│   └── data/
│       ├── products.csv               # Sample data
│       └── rules.md                   # Business rules
│
├── 🧪 Testing
│   └── tests/
│       ├── final_system_test.py
│       ├── test_persona_styling.py
│       └── test_hallucination_prevention.py
│
├── 🔧 Scripts & Tools
│   └── scripts/
│       ├── demo_4_questions.py
│       ├── persona_comparison.py
│       └── [deployment scripts]
│
├── 🐳 Docker Configuration
│   └── docker/
│       ├── redis.conf
│       ├── prometheus.yml
│       └── grafana/ (configs)
│
├── 📚 Documentation
│   ├── COMPLETE_DEPLOYMENT_PACKAGE.md # Main docs
│   ├── FILE_INVENTORY.md              # File listing
│   ├── ESSENTIAL_FILES.md             # Essential files
│   └── docs/ (comprehensive)
│
├── 📂 Archive
│   └── old_ver/ (old versions)
│
└── 🗃️  Runtime
    ├── logs/ (runtime logs)
    └── vector_db/ (vector storage)
\`\`\`

## File Count Summary
- Core files: $(find . -maxdepth 1 -name "*.py" -o -name "*.sh" -o -name "Dockerfile*" -o -name "docker-compose*" -o -name "requirements.txt" | wc -l)
- Source files: $(find src/ -name "*.py" 2>/dev/null | wc -l)
- Test files: $(find tests/ -name "*.py" 2>/dev/null | wc -l)
- Scripts: $(find scripts/ -type f 2>/dev/null | wc -l)
- Documentation: $(find docs/ -name "*.md" 2>/dev/null | wc -l)
- Old versions: $(find old_ver/ -type f 2>/dev/null | wc -l)

Total files: $(find . -type f | wc -l)
EOF

    print_action "Created FINAL_DIRECTORY_STRUCTURE.md"
}

# Main execution
main() {
    echo ""
    print_info "Starting advanced file organization..."
    
    identify_old_files
    echo ""
    
    move_old_files
    echo ""
    
    organize_misplaced_files
    echo ""
    
    clean_duplicates
    echo ""
    
    update_production_config
    echo ""
    
    create_essential_files_list
    echo ""
    
    if validate_essential_files; then
        print_action "File validation passed"
    else
        print_error "File validation failed - check missing files"
        return 1
    fi
    echo ""
    
    create_final_structure_report
    echo ""
    
    print_action "Advanced file organization completed!"
    echo "================================================="
    print_info "Summary:"
    echo "  📁 Old files moved to old_ver/"
    echo "  🗂️  Files organized by purpose"
    echo "  🧹 Duplicates cleaned up"
    echo "  ⚙️  Production config updated"
    echo "  📋 Essential files validated"
    echo "  📊 Structure documented"
    echo ""
    print_info "Next: Run comprehensive tests..."
    echo "  ./validate_docker_deployment.sh"
}

main
