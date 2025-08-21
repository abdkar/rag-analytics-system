# RAG & Analytics System - Docker Deployment Guide

## 🚀 Quick Start

### Development Mode
```bash
# 1. Set up environment
cp .env.template .env.development
# Edit .env.development with your API keys

# 2. Start development environment
./deploy-dev.sh
```

### Production Mode
```bash
# 1. Set up environment
cp .env.template .env.production
# Edit .env.production with your API keys

# 2. Deploy to production
./deploy.sh
```

## 📁 Project Structure

```
APP/
├── 📁 src/                 # Source code
│   ├── config.py           # Environment configuration
│   └── data_stores/        # Data processing modules
├── 📁 data/                # Sample datasets
├── 📁 docker/              # Docker configurations
├── 📁 scripts/             # Deployment and demo scripts
├── 📁 tests/               # Test suite
├── 📁 docs/                # Documentation
├── 📁 logs/                # Application logs
├── 📁 vector_db/           # Vector database storage
└── 📁 old_ver/             # Archived versions
```

## 🐳 Docker Deployment Options

### Option 1: Simple Deployment
```bash
# Basic deployment with core features
docker-compose up -d
```

### Option 2: With Caching
```bash
# Deploy with Redis caching
docker-compose --profile with-cache up -d
```

### Option 3: Full Monitoring Stack
```bash
# Deploy with Prometheus + Grafana monitoring
docker-compose --profile monitoring up -d
```

### Option 4: Everything
```bash
# Deploy all services
docker-compose --profile with-cache --profile monitoring up -d
```

## 🔧 Configuration Management

### Environment Files
- `.env.template` - Template for environment variables
- `.env.development` - Development configuration
- `.env.production` - Production configuration
- `.env` - Active configuration (created from above)

### Required API Keys
1. **Gemini API Key**: Get from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. **Ngrok Auth Token**: Get from [Ngrok Dashboard](https://dashboard.ngrok.com/get-started/your-authtoken)

### Optional API Keys
- OpenAI API Key (for future extensions)
- Anthropic API Key (for future extensions)

## 📊 Monitoring & Observability

### Built-in Endpoints
- **Health Check**: `GET /health`
- **API Documentation**: `GET /docs`
- **Metrics**: `GET /metrics` (when monitoring enabled)

### Monitoring Stack (Optional)
- **Prometheus**: http://localhost:9090 (metrics collection)
- **Grafana**: http://localhost:3000 (dashboards) - admin/admin123
- **Redis**: localhost:6379 (caching)

## 🛠️ Development Tools

### File Management
```bash
# Organize files and clean cache
./manage_files.sh

# Individual operations
./manage_files.sh organize  # Organize files only
./manage_files.sh clean     # Clean cache only
./manage_files.sh validate  # Validate structure only
```

### Testing
```bash
# Run comprehensive tests
docker-compose exec rag-analytics python3 -m pytest tests/

# Test API endpoints
curl http://localhost:8000/health
curl -X POST http://localhost:8000/query -H "Content-Type: application/json" \
  -d '{"question": "What are the top 3 products?", "persona": "analyst"}'
```

### Logs and Debugging
```bash
# View logs
docker-compose logs -f rag-analytics

# Enter container for debugging
docker-compose exec rag-analytics bash

# Monitor resource usage
docker stats
```

## 🔒 Security Features

- **Non-root user**: Containers run as unprivileged user
- **Read-only data**: Data volumes mounted as read-only
- **Health checks**: Automatic service health monitoring
- **Environment isolation**: Separate dev/prod configurations

## 🚀 Deployment Strategies

### Local Development
1. Use `./deploy-dev.sh` for hot-reloading development
2. Edit code directly, changes reflect immediately
3. Debug with full logging enabled

### Production Deployment
1. Use `./deploy.sh` for production deployment
2. Optimized multi-stage Docker builds
3. Health checks and automatic restarts
4. Optional monitoring and caching

### Cloud Deployment
1. Build and push to registry:
   ```bash
   docker build -t your-registry/rag-analytics .
   docker push your-registry/rag-analytics
   ```
2. Deploy with your cloud provider's orchestration
3. Use environment-specific `.env` files

## 📋 Maintenance

### Updates
```bash
# Update dependencies
pip-compile requirements.in
docker-compose build --no-cache

# Update Docker images
docker-compose pull
docker-compose up -d
```

### Backup
```bash
# Backup vector database
tar -czf vector_db_backup.tar.gz vector_db/

# Backup logs
tar -czf logs_backup.tar.gz logs/
```

### Cleanup
```bash
# Remove old containers and images
docker system prune -a

# Clean application cache
./manage_files.sh clean
```

## 🆘 Troubleshooting

### Common Issues

1. **Port conflicts**: Change ports in docker-compose.yml
2. **API key errors**: Verify .env file configuration
3. **Memory issues**: Increase Docker memory allocation
4. **Permission errors**: Check file ownership and permissions

### Debug Commands
```bash
# Check service status
docker-compose ps

# View detailed logs
docker-compose logs --details rag-analytics

# Test API connectivity
curl -v http://localhost:8000/health

# Check environment variables
docker-compose exec rag-analytics env | grep API
```

### Getting Help
1. Check logs: `docker-compose logs`
2. Validate configuration: `./manage_files.sh validate`
3. Test API keys: `python3 check_api_keys.py`
4. Review FILE_INVENTORY.md for file structure

## 🎯 Performance Optimization

### Resource Allocation
- **Memory**: 2GB minimum, 4GB recommended
- **CPU**: 2 cores minimum, 4 cores recommended
- **Storage**: 10GB for vector database and logs

### Scaling Options
- **Horizontal**: Multiple container instances with load balancer
- **Vertical**: Increase container resource limits
- **Caching**: Enable Redis profile for improved response times

---

**🎉 Your RAG & Analytics System is ready for production!**

For more details, see individual documentation files in the `docs/` directory.
