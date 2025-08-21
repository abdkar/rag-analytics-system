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