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