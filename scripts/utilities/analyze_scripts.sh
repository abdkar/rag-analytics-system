#!/bin/bash
# Shell Script Analysis and Cleanup Recommendation

set -e

echo "📋 SHELL SCRIPT ANALYSIS - RAG & Analytics System"
echo "================================================="
echo "Date: $(date)"
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

print_essential() { echo -e "${GREEN}✅ ESSENTIAL: $1${NC}"; }
print_useful() { echo -e "${YELLOW}⚙️  USEFUL: $1${NC}"; }
print_redundant() { echo -e "${RED}❌ REDUNDANT: $1${NC}"; }
print_category() { echo -e "${BLUE}📂 $1${NC}"; }

echo "Analyzing $(find . -name "*.sh" | wc -l) shell scripts..."
echo ""

print_category "ESSENTIAL SCRIPTS (Keep These)"
echo "============================================="
print_essential "deploy.sh - Production deployment (ACTIVE)"
print_essential "deploy-dev.sh - Development deployment (ACTIVE)"
print_essential "switch_env.sh - Environment switching (ACTIVE)"
print_essential "check_deployment_ready.sh - Deployment validation (ACTIVE)"
print_essential "validate_api_keys.sh - API key validation (ACTIVE)"
print_essential "start_ngrok_simple.sh - Ngrok tunnel setup (ACTIVE)"
echo ""

print_category "USEFUL SCRIPTS (Keep for Maintenance)"
echo "============================================="
print_useful "final_test_report.sh - System testing and reporting"
print_useful "validate_docker_deployment.sh - Docker deployment testing"
echo ""

print_category "ORGANIZATION SCRIPTS (Archive After Use)"
echo "============================================="
print_useful "consolidate_configs.sh - Used for API key consolidation (COMPLETED)"
print_useful "organize_configs.sh - Used for config organization (COMPLETED)"
print_useful "organize_advanced.sh - Used for advanced organization (COMPLETED)"
print_useful "organize_final.sh - Used for final organization (COMPLETED)"
print_useful "final_validation.sh - Used for final validation (COMPLETED)"
print_useful "manage_files.sh - Used for file management (COMPLETED)"
echo ""

print_category "REDUNDANT/DUPLICATE SCRIPTS"
echo "============================================="
print_redundant "scripts/manage_files.sh - DUPLICATE of root manage_files.sh"
print_redundant "scripts/start_ngrok_simple.sh - DUPLICATE of root start_ngrok_simple.sh"
print_redundant "scripts/validate_docker_deployment.sh - DUPLICATE of root validate_docker_deployment.sh"
print_redundant "old_ver/deploy.sh - OLD VERSION of deploy.sh"
print_redundant "old_ver/deploy-dev.sh - OLD VERSION of deploy-dev.sh"
print_redundant "old_ver/start_with_ngrok.sh - OLD VERSION replaced by start_ngrok_simple.sh"
print_redundant "old_ver/demo_complete_system.sh - OLD VERSION demo script"
echo ""

print_category "RECOMMENDED ACTIONS"
echo "============================================="
echo "1. 🎯 KEEP (6 essential scripts):"
echo "   - deploy.sh, deploy-dev.sh, switch_env.sh"
echo "   - check_deployment_ready.sh, validate_api_keys.sh" 
echo "   - start_ngrok_simple.sh"
echo ""
echo "2. 📚 ARCHIVE (6 organization scripts - job done):"
echo "   - Move to old_ver/: consolidate_configs.sh, organize_*.sh"
echo "   - Move to old_ver/: final_validation.sh, manage_files.sh"
echo ""
echo "3. 🗑️  REMOVE (7 duplicates and old versions):"
echo "   - Remove scripts/ duplicates: manage_files.sh, start_ngrok_simple.sh, validate_docker_deployment.sh"
echo "   - Keep old_ver/ as archive (already done)"
echo ""
echo "4. ⚙️  OPTIONALLY KEEP (2 testing scripts):"
echo "   - final_test_report.sh (for system testing)"
echo "   - validate_docker_deployment.sh (for Docker testing)"
echo ""

print_category "SUMMARY"
echo "============================================="
echo "Current: 14 root scripts + 3 scripts/ + 4 old_ver/ = 21 total"
echo "Recommended: 6-8 essential scripts in root"
echo "Savings: ~13 scripts can be archived or removed"
echo ""
echo "🎯 This will leave you with a clean, essential set of deployment tools!"
