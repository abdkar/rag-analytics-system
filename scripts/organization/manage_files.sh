#!/bin/bash
# Complete File Management and Organization Script

set -e

echo "📁 RAG & Analytics System - File Management"
echo "==========================================="

# Function to create directory if it doesn't exist
create_dir() {
    if [ ! -d "$1" ]; then
        mkdir -p "$1"
        echo "✅ Created directory: $1"
    else
        echo "📁 Directory exists: $1"
    fi
}

# Function to move files to appropriate directories
organize_files() {
    echo "🗂️  Organizing files..."
    
    # Create directory structure
    create_dir "src/data_stores"
    create_dir "tests"
    create_dir "docs"
    create_dir "scripts"
    create_dir "docker"
    create_dir "logs"
    create_dir "vector_db"
    create_dir "old_ver"
    
    # Move test files
    if ls test_*.py 1> /dev/null 2>&1; then
        mv test_*.py tests/ 2>/dev/null || true
        echo "✅ Moved test files to tests/"
    fi
    
    # Move demo files to scripts
    if ls demo_*.py 1> /dev/null 2>&1; then
        mv demo_*.py scripts/ 2>/dev/null || true
        echo "✅ Moved demo files to scripts/"
    fi
    
    # Move shell scripts
    if ls *.sh 1> /dev/null 2>&1; then
        cp *.sh scripts/ 2>/dev/null || true
        echo "✅ Copied shell scripts to scripts/"
    fi
    
    # Move Docker files
    if [ -f "Dockerfile" ]; then
        cp Dockerfile docker/
        echo "✅ Copied Dockerfile to docker/"
    fi
    
    if [ -f "docker-compose.yml" ]; then
        cp docker-compose.yml docker/
        echo "✅ Copied docker-compose.yml to docker/"
    fi
}

# Function to clean up cache and temporary files
clean_cache() {
    echo "🧹 Cleaning cache and temporary files..."
    
    # Remove Python cache
    find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
    find . -name "*.pyc" -delete 2>/dev/null || true
    find . -name "*.pyo" -delete 2>/dev/null || true
    
    # Remove log files (except in logs directory)
    find . -name "*.log" -not -path "./logs/*" -delete 2>/dev/null || true
    
    # Remove temporary files
    find . -name "*.tmp" -delete 2>/dev/null || true
    find . -name "*.temp" -delete 2>/dev/null || true
    
    echo "✅ Cache and temporary files cleaned"
}

# Function to validate file structure
validate_structure() {
    echo "🔍 Validating file structure..."
    
    required_files=(
        "requirements.txt"
        "standalone_enhanced_api.py"
        "src/config.py"
        "src/data_stores/enhanced_data_manager.py"
        "data/products.csv"
        "data/rules.md"
    )
    
    for file in "${required_files[@]}"; do
        if [ -f "$file" ]; then
            echo "✅ Found: $file"
        else
            echo "❌ Missing: $file"
        fi
    done
}

# Function to create development vs production configurations
create_configs() {
    echo "⚙️  Creating configuration files..."
    
    # Create .env.development
    cat > .env.development << EOF
# Development Environment Configuration
APP_ENV=development
DEBUG=true
LOG_LEVEL=DEBUG

# API Keys (replace with your actual keys)
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
NGROK_AUTHTOKEN=your_ngrok_authtoken_here

# Development specific settings
RELOAD=true
HOST=127.0.0.1
PORT=8000
EOF

    # Create .env.production
    cat > .env.production << EOF
# Production Environment Configuration
APP_ENV=production
DEBUG=false
LOG_LEVEL=INFO

# API Keys (replace with your actual keys)
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
NGROK_AUTHTOKEN=your_ngrok_authtoken_here

# Production specific settings
RELOAD=false
HOST=0.0.0.0
PORT=8000
WORKERS=4
EOF

    echo "✅ Created environment configuration files"
}

# Function to generate file inventory
generate_inventory() {
    echo "📋 Generating file inventory..."
    
    cat > FILE_INVENTORY.md << EOF
# RAG & Analytics System - File Inventory

Generated on: $(date)

## Core Application Files
$(find . -maxdepth 1 -name "*.py" -type f | sort)

## Configuration Files
$(find . -maxdepth 1 -name "*.env*" -o -name "*.yml" -o -name "*.yaml" -o -name "*.toml" -type f | sort)

## Data Files
$(find data/ -type f 2>/dev/null | sort || echo "No data directory found")

## Source Code
$(find src/ -name "*.py" -type f 2>/dev/null | sort || echo "No src directory found")

## Tests
$(find tests/ -name "*.py" -type f 2>/dev/null | sort || echo "No tests directory found")

## Documentation
$(find docs/ -name "*.md" -type f 2>/dev/null | sort || echo "No docs directory found")

## Scripts
$(find scripts/ -type f 2>/dev/null | sort || echo "No scripts directory found")

## Docker Files
$(find . -name "Dockerfile*" -o -name "docker-compose*" -type f | sort)

## Total Files: $(find . -type f | wc -l)
## Total Directories: $(find . -type d | wc -l)
EOF

    echo "✅ Generated FILE_INVENTORY.md"
}

# Main execution
main() {
    echo "🚀 Starting file management..."
    
    # Check if we're in the right directory
    if [ ! -f "standalone_enhanced_api.py" ]; then
        echo "❌ Not in the correct directory. Please run from the APP root."
        exit 1
    fi
    
    organize_files
    clean_cache
    validate_structure
    create_configs
    generate_inventory
    
    echo ""
    echo "🎉 File management completed successfully!"
    echo "===========================================" 
    echo "📁 Directory structure organized"
    echo "🧹 Cache files cleaned"
    echo "⚙️  Configuration files created"
    echo "📋 File inventory generated"
    echo ""
    echo "📝 Next steps:"
    echo "   1. Review FILE_INVENTORY.md"
    echo "   2. Update .env files with your API keys"
    echo "   3. Run: ./deploy.sh for production deployment"
    echo "   4. Or run: docker-compose up for local testing"
}

# Check for command line arguments
case "${1:-}" in
    "organize")
        organize_files
        ;;
    "clean")
        clean_cache
        ;;
    "validate")
        validate_structure
        ;;
    "configs")
        create_configs
        ;;
    "inventory")
        generate_inventory
        ;;
    *)
        main
        ;;
esac
