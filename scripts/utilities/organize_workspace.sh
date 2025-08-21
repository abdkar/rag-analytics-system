#!/bin/bash

# 🗂️ Complete Workspace Organization Script
# Organizes all files into proper directory structure

echo "🗂️ Starting Complete Workspace Organization..."
echo "================================================"

# Create organized directory structure
echo "📁 Creating organized directory structure..."

# Main directories
mkdir -p deployment/{docker,scripts}
mkdir -p documentation/{reports,guides,analysis}
mkdir -p testing/{integration,unit,validation}
mkdir -p scripts/{deployment,utilities,demo}
mkdir -p archive/{old_versions,temp_files}

echo "✅ Directory structure created"

# 🚀 DEPLOYMENT FILES
echo "📦 Organizing deployment files..."
mv deploy.sh deployment/scripts/ 2>/dev/null || true
mv deploy-dev.sh deployment/scripts/ 2>/dev/null || true
mv docker-compose.yml deployment/docker/ 2>/dev/null || true
mv docker-compose.dev.yml deployment/docker/ 2>/dev/null || true
mv Dockerfile deployment/docker/ 2>/dev/null || true
mv Dockerfile.optimized deployment/docker/ 2>/dev/null || true
mv validate_docker_deployment.sh deployment/scripts/ 2>/dev/null || true
mv quick_start.sh deployment/scripts/ 2>/dev/null || true

# 📚 DOCUMENTATION FILES
echo "📚 Organizing documentation..."
mv *.md documentation/reports/ 2>/dev/null || true
# Keep README.md in root
cp documentation/reports/README.md . 2>/dev/null || true

# Move specific guides to guides folder
mv documentation/reports/DOCKER_DEPLOYMENT_GUIDE.md documentation/guides/ 2>/dev/null || true

# 🧪 TESTING FILES
echo "🧪 Organizing testing files..."
mv test_*.py testing/integration/ 2>/dev/null || true
mv *test*.py testing/integration/ 2>/dev/null || true
mv comprehensive_test_final.py testing/integration/ 2>/dev/null || true
mv data_verification_test.py testing/validation/ 2>/dev/null || true
mv final_validation.sh testing/validation/ 2>/dev/null || true
mv final_test_report.sh testing/integration/ 2>/dev/null || true
mv validation_output.log testing/validation/ 2>/dev/null || true

# 🎭 DEMO FILES
echo "🎭 Organizing demo files..."
mv demo_*.py scripts/demo/ 2>/dev/null || true
mv demo_*.sh scripts/demo/ 2>/dev/null || true
mv persona_comparison.py scripts/demo/ 2>/dev/null || true
mv ask_5_questions.py scripts/demo/ 2>/dev/null || true

# 🛠️ UTILITY SCRIPTS
echo "🛠️ Organizing utility scripts..."
mv analyze_scripts.sh scripts/utilities/ 2>/dev/null || true
mv cleanup_scripts.sh scripts/utilities/ 2>/dev/null || true
mv consolidate_configs.sh scripts/utilities/ 2>/dev/null || true
mv manage_files.sh scripts/utilities/ 2>/dev/null || true
mv organize_*.sh scripts/utilities/ 2>/dev/null || true
mv switch_env.sh scripts/utilities/ 2>/dev/null || true
mv start_ngrok_simple.sh scripts/deployment/ 2>/dev/null || true

# 🐍 PYTHON SCRIPTS
echo "🐍 Organizing Python scripts..."
mv api_response_analysis.py scripts/utilities/ 2>/dev/null || true
mv run_local*.py scripts/deployment/ 2>/dev/null || true
mv start_with_env_ngrok.py scripts/deployment/ 2>/dev/null || true

# 📦 ARCHIVE OLD VERSIONS
echo "📦 Archiving old versions..."
mv standalone_enhanced_api_with_personas.py archive/old_versions/ 2>/dev/null || true
mv main.py archive/old_versions/ 2>/dev/null || true

# 🧹 CLEANUP
echo "🧹 Cleaning up..."
rm -rf __pycache__ 2>/dev/null || true

# Create organized structure summary
cat > ORGANIZED_STRUCTURE.md << 'EOF'
# 🗂️ Organized Workspace Structure

## 📁 Directory Organization

### 🚀 Core Application
- `standalone_enhanced_api.py` - Main FastAPI application
- `check_api_keys.py` - Configuration validator
- `requirements.txt` - Python dependencies
- `run_script.sh` - Script execution helper

### 🚢 Deployment (`deployment/`)
- `scripts/` - Deployment scripts (deploy.sh, deploy-dev.sh)
- `docker/` - Docker configurations and compose files

### 📚 Documentation (`documentation/`)
- `reports/` - All markdown reports and documentation
- `guides/` - User guides and deployment guides
- `analysis/` - Analysis reports and findings

### 🧪 Testing (`testing/`)
- `integration/` - Integration and system tests
- `unit/` - Unit tests
- `validation/` - Validation scripts and logs

### 🎭 Scripts (`scripts/`)
- `deployment/` - Deployment and startup scripts
- `demo/` - Demo and persona comparison scripts
- `utilities/` - Utility and management scripts

### 📊 Data & Configuration
- `data/` - CSV files and knowledge base
- `src/` - Source code modules
- `config/` - Environment configurations
- `vector_db/` - Vector database storage

### 📦 Archive (`archive/`)
- `old_versions/` - Archived old files
- `temp_files/` - Temporary files

## ✅ Organization Benefits
- Clear separation of concerns
- Easy navigation and maintenance
- Proper version control structure
- Professional project layout
EOF

echo ""
echo "✅ ORGANIZATION COMPLETE!"
echo "========================="
echo "📁 Files organized into logical directories"
echo "📚 Documentation consolidated"
echo "🧪 Tests properly categorized"
echo "🚀 Deployment files grouped"
echo "📊 View ORGANIZED_STRUCTURE.md for details"
echo ""
echo "🎯 Next steps:"
echo "   - Review organized structure"
echo "   - Update any hardcoded paths"
echo "   - Test deployment scripts"
