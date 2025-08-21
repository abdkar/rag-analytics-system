# Configuration Management

This directory contains all configuration files for the RAG & Analytics System.

## Directory Structure

```
config/
├── README.md                    # This file
├── environments/               # Environment-specific configurations
│   ├── .env.template          # Master template
│   ├── .env.development       # Development settings
│   └── .env.production        # Production settings (with actual API keys)
└── docker/                    # Docker-specific configurations
    ├── Dockerfile.optimized   # Multi-stage optimized build
    └── docker-compose.dev.yml # Development overrides
```

## Environment Management

The system uses a centralized environment switching system:

### Commands
```bash
# Switch environments
./switch_env.sh development     # Switch to development
./switch_env.sh production      # Switch to production
./switch_env.sh template        # Reset to clean template

# Validate configuration
./validate_api_keys.sh          # Validate API keys
./check_deployment_ready.sh     # Full deployment check

# Check current status
python3 check_api_keys.py       # Detailed API key status
```

### Environment Files
- **`.env.template`**: Clean template with placeholder values
- **`.env.development`**: Development configuration
- **`.env.production`**: Production configuration with actual API keys

The active configuration is always in the root `.env` file.

## API Key Management

✅ **Production Ready**: The production configuration contains actual API keys:
- **Gemini API**: Configured for LLM functionality
- **Ngrok Token**: Configured for public tunneling

### Security Notes
- Production keys are only in `config/environments/.env.production`
- Template and development configs use placeholder values
- Root `.env` is copied from environment configs via `switch_env.sh`

## Docker Deployment

### Standard Deployment
```bash
docker-compose up -d
```

### Development Deployment
```bash
docker-compose -f docker-compose.yml -f config/docker/docker-compose.dev.yml up -d
```

### Optimized Production Build
Use `config/docker/Dockerfile.optimized` for multi-stage builds.

## File Organization

- **Root**: Active deployment files (`.env`, `Dockerfile`, `docker-compose.yml`)
- **Config**: Organized configuration files and templates
- **Scripts**: Deployment and management scripts in root for easy access
- **Old_ver**: Archived old files and backups

This organization provides:
- Easy environment switching
- Secure API key management  
- Clean separation of active vs template files
- Ready-to-deploy configuration
