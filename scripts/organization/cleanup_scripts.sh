#!/bin/bash
# Script Cleanup and Organization Tool

set -e

echo "🧹 SHELL SCRIPT CLEANUP - RAG & Analytics System"
echo "================================================"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

print_success() { echo -e "${GREEN}✅ $1${NC}"; }
print_action() { echo -e "${YELLOW}🔧 $1${NC}"; }
print_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }

# Show current state
print_info "Current script count: $(find . -name "*.sh" | wc -l) total scripts"
echo "Root scripts: $(ls -1 *.sh | wc -l)"
echo "Scripts/ directory: $(find scripts/ -name "*.sh" | wc -l)"
echo "Old_ver/ scripts: $(find old_ver/ -name "*.sh" | wc -l)"
echo ""

# Option 1: Conservative cleanup (recommended)
conservative_cleanup() {
    print_action "OPTION 1: Conservative Cleanup (Recommended)"
    echo "=============================================="
    
    print_info "This will:"
    echo "✅ Keep 6 essential deployment scripts in root"
    echo "✅ Keep 2 useful testing scripts in root"  
    echo "📚 Archive 6 organization scripts to old_ver/"
    echo "🗑️  Remove 3 duplicate scripts from scripts/"
    echo ""
    
    read -p "Proceed with conservative cleanup? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        print_action "Moving organization scripts to old_ver..."
        
        # Move completed organization scripts to old_ver
        organization_scripts=(
            "consolidate_configs.sh"
            "organize_configs.sh" 
            "organize_advanced.sh"
            "organize_final.sh"
            "final_validation.sh"
            "manage_files.sh"
        )
        
        for script in "${organization_scripts[@]}"; do
            if [ -f "$script" ]; then
                mv "$script" old_ver/
                print_success "Archived $script"
            fi
        done
        
        print_action "Removing duplicate scripts from scripts/..."
        
        # Remove duplicates from scripts/ directory
        duplicates=(
            "scripts/manage_files.sh"
            "scripts/start_ngrok_simple.sh" 
            "scripts/validate_docker_deployment.sh"
        )
        
        for script in "${duplicates[@]}"; do
            if [ -f "$script" ]; then
                rm "$script"
                print_success "Removed duplicate $script"
            fi
        done
        
        print_success "Conservative cleanup completed!"
        show_final_state
    fi
}

# Option 2: Minimal essential only
minimal_cleanup() {
    print_action "OPTION 2: Minimal Essential Only (Advanced)"
    echo "=============================================="
    
    print_info "This will:"
    echo "✅ Keep only 6 essential deployment scripts"
    echo "📚 Archive ALL other scripts to old_ver/"
    echo "🗑️  Remove scripts/ directory entirely"
    echo ""
    
    read -p "Proceed with minimal cleanup? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        print_action "Moving all non-essential scripts to old_ver..."
        
        # Essential scripts to keep
        essential_scripts=(
            "deploy.sh"
            "deploy-dev.sh"
            "switch_env.sh"
            "check_deployment_ready.sh"
            "validate_api_keys.sh"
            "start_ngrok_simple.sh"
        )
        
        # Move all other scripts to old_ver
        for script in *.sh; do
            if [[ ! " ${essential_scripts[@]} " =~ " ${script} " ]]; then
                mv "$script" old_ver/
                print_success "Archived $script"
            fi
        done
        
        # Remove scripts directory
        if [ -d "scripts" ]; then
            mv scripts/* old_ver/ 2>/dev/null || true
            rmdir scripts 2>/dev/null || true
            print_success "Moved scripts/ contents to old_ver/"
        fi
        
        print_success "Minimal cleanup completed!"
        show_final_state
    fi
}

# Show final state
show_final_state() {
    echo ""
    print_info "FINAL STATE"
    echo "============"
    echo "Root scripts remaining: $(ls -1 *.sh 2>/dev/null | wc -l)"
    echo "Scripts in old_ver/: $(find old_ver/ -name "*.sh" | wc -l)"
    echo ""
    print_info "Remaining root scripts:"
    ls -1 *.sh 2>/dev/null || echo "No scripts in root"
    echo ""
    print_success "✨ Your script organization is now clean and minimal!"
}

# Main menu
main_menu() {
    echo "Choose cleanup option:"
    echo "1) Conservative cleanup (recommended) - Keep 8 scripts"
    echo "2) Minimal essential only - Keep 6 scripts"  
    echo "3) Show current state only"
    echo "4) Exit"
    echo ""
    read -p "Enter choice (1-4): " choice
    
    case $choice in
        1) conservative_cleanup ;;
        2) minimal_cleanup ;;
        3) show_current_state ;;
        4) echo "Exiting..."; exit 0 ;;
        *) echo "Invalid choice"; main_menu ;;
    esac
}

show_current_state() {
    print_info "CURRENT STATE"
    echo "============="
    echo "Root scripts ($(ls -1 *.sh | wc -l)):"
    ls -1 *.sh
    echo ""
    echo "Scripts/ directory ($(find scripts/ -name "*.sh" | wc -l)):"
    find scripts/ -name "*.sh" | sort
    echo ""
    echo "Old_ver/ scripts ($(find old_ver/ -name "*.sh" | wc -l)):"
    find old_ver/ -name "*.sh" | sort
}

# Run main menu
main_menu
