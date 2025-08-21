#!/bin/bash
# Quick Setup Script for RAG & Analytics System
# Makes it easy for new users to get started

set -e

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m'

print_success() { echo -e "${GREEN}✅ $1${NC}"; }
print_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }
print_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
print_error() { echo -e "${RED}❌ $1${NC}"; }

echo "🚀 RAG & Analytics System - Quick Setup"
echo "======================================"
echo ""

# Function to show system status
show_status() {
    print_info "Checking system status..."
    
    # Check Python
    if command -v python3 &> /dev/null; then
        python_version=$(python3 --version 2>&1)
        print_success "Python: $python_version"
    else
        print_error "Python 3 not found! Please install Python 3.8+"
        exit 1
    fi
    
    # Check Docker
    if command -v docker &> /dev/null; then
        docker_version=$(docker --version 2>&1)
        print_success "Docker: $docker_version"
    else
        print_warning "Docker not found (optional for local development)"
    fi
    
    # Check API Keys
    print_info "Checking API configuration..."
    if python3 check_api_keys.py | grep -q "LLM Capabilities: ✅ Enabled"; then
        print_success "API Keys: Configured and working"
    else
        print_warning "API Keys: Need configuration (system will work in demo mode)"
    fi
    
    echo ""
}

# Function to run quick start demo
run_quick_start() {
    print_info "Starting quick demo..."
    
    # Check if system is already running
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        print_success "System already running at http://localhost:8000"
    else
        print_info "Starting the system..."
        ./deploy-dev.sh &
        
        # Wait for system to start
        echo "⏳ Waiting for system to start..."
        for i in {1..30}; do
            if curl -f http://localhost:8000/health > /dev/null 2>&1; then
                print_success "System started successfully!"
                break
            fi
            sleep 2
            echo -n "."
        done
        echo ""
    fi
    
    # Run demo
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        print_info "Running interactive demo..."
        python3 scripts/demo_4_questions.py
    else
        print_error "System failed to start. Check logs with: docker-compose logs"
    fi
}

# Function to show next steps
show_next_steps() {
    echo ""
    print_success "🎉 Setup Complete! Here's what you can do:"
    echo ""
    echo "📊 QUICK ACCESS:"
    echo "   🌐 Web Interface: http://localhost:8000/docs"
    echo "   📱 API Endpoint: http://localhost:8000/query"
    echo "   ❤️  Health Check: http://localhost:8000/health"
    echo ""
    echo "🧪 TESTING:"
    echo "   ./run_script.sh testing final_test_report.sh   # Full system test"
    echo "   python3 tests/final_system_test.py            # API tests"
    echo "   python3 scripts/persona_comparison.py         # Persona demo"
    echo ""
    echo "⚙️  MANAGEMENT:"
    echo "   ./switch_env.sh production                     # Switch to production"
    echo "   ./deploy.sh                                    # Production deployment"
    echo "   python3 check_api_keys.py                     # Check configuration"
    echo ""
    echo "📚 SAMPLE QUERIES:"
    echo "   Analytics: 'What are the top 5 products by revenue?'"
    echo "   Semantic:  'What are the pricing rules for electronics?'"
    echo "   Hybrid:    'How do pricing strategies affect sales?'"
    echo ""
    print_info "💡 Tip: Check README.md for the complete user guide!"
}

# Main menu
show_menu() {
    echo "What would you like to do?"
    echo ""
    echo "1. 📊 Check System Status"
    echo "2. 🚀 Quick Start Demo"
    echo "3. 🧪 Run All Tests"
    echo "4. ✅ Validate README Examples"
    echo "5. ⚙️  Deploy Production"
    echo "6. 📚 View Documentation"
    echo "7. ❓ Show Help"
    echo "8. 🚪 Exit"
    echo ""
    read -p "Choose option (1-8): " choice
    
    case $choice in
        1)
            show_status
            ;;
        2)
            run_quick_start
            ;;
        3)
            print_info "Running comprehensive tests..."
            ./run_script.sh testing final_test_report.sh
            ;;
        4)
            print_info "Validating README examples..."
            python3 scripts/validation/simple_readme_test.py
            ;;
        5)
            print_info "Deploying to production..."
            ./deploy.sh
            ;;
        6)
            print_info "Opening documentation..."
            if command -v less &> /dev/null; then
                less README.md
            else
                cat README.md
            fi
            ;;
        7)
            print_info "Available commands:"
            echo ""
            echo "📁 File Organization:"
            echo "   ./run_script.sh                    # See all organized scripts"
            echo "   ls scripts/*/                      # Browse script categories"
            echo ""
            echo "🔧 Configuration:"
            echo "   ./switch_env.sh [env]              # Switch environments"
            echo "   python3 check_api_keys.py         # Check API status"
            echo ""
            echo "🚀 Deployment:"
            echo "   ./deploy.sh                        # Production deployment"
            echo "   ./deploy-dev.sh                    # Development deployment"
            echo ""
            echo "🧪 Testing:"
            echo "   ./run_script.sh testing [script]   # Run specific tests"
            echo "   python3 tests/[test_file].py       # Run individual tests"
            echo "   python3 scripts/validation/simple_readme_test.py  # README validation"
            ;;
        8)
            print_success "Thanks for using RAG & Analytics System! 👋"
            exit 0
            ;;
        *)
            print_warning "Invalid choice. Please select 1-8."
            ;;
    esac
    
    echo ""
    read -p "Press Enter to continue..." 
    show_menu
}

# Main execution
main() {
    # Show initial status
    show_status
    
    # If first argument is provided, run that option directly
    if [ $# -gt 0 ]; then
        case $1 in
            "status"|"--status")
                show_status
                ;;
            "demo"|"--demo")
                run_quick_start
                ;;
            "test"|"--test")
                ./run_script.sh testing final_test_report.sh
                ;;
            "deploy"|"--deploy")
                ./deploy.sh
                ;;
            "help"|"--help")
                show_next_steps
                ;;
            *)
                print_warning "Unknown option: $1"
                echo "Available options: status, demo, test, deploy, help"
                ;;
        esac
    else
        # Show interactive menu
        show_menu
    fi
    
    # Show next steps at the end
    show_next_steps
}

# Run main with all arguments
main "$@"
