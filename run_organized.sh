#!/bin/bash
# Organized script runner

SCRIPT_TYPE="$1"
SCRIPT_NAME="$2"

case "$SCRIPT_TYPE" in
    "deploy")
        echo "🚀 Running deployment script: $SCRIPT_NAME"
        cd deployment/scripts/
        ./"$SCRIPT_NAME"
        ;;
    "test")
        echo "🧪 Running test: $SCRIPT_NAME"
        cd testing/integration/
        python3 "$SCRIPT_NAME"
        ;;
    "demo")
        echo "🎭 Running demo: $SCRIPT_NAME"
        cd scripts/demo/
        python3 "$SCRIPT_NAME"
        ;;
    "utility")
        echo "🛠️ Running utility: $SCRIPT_NAME"
        cd scripts/utilities/
        ./"$SCRIPT_NAME"
        ;;
    *)
        echo "Usage: $0 [deploy|test|demo|utility] [script_name]"
        echo ""
        echo "Examples:"
        echo "  $0 deploy deploy.sh"
        echo "  $0 test final_system_test.py"
        echo "  $0 demo demo_4_questions.py"
        echo "  $0 utility cleanup_scripts.sh"
        ;;
esac
