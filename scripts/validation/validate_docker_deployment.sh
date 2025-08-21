#!/bin/bash
# Final Docker Deployment Validation Script

set -e

echo "🔥 RAG & Analytics System - Final Docker Deployment Test"
echo "======================================================="

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# Function to check if a service is running
check_service() {
    local service_name=$1
    local port=$2
    local max_attempts=30
    local attempt=1

    print_info "Checking $service_name on port $port..."
    
    while [ $attempt -le $max_attempts ]; do
        if curl -s -f http://localhost:$port/health > /dev/null 2>&1 || \
           curl -s -f http://localhost:$port > /dev/null 2>&1; then
            print_status "$service_name is running and responding"
            return 0
        fi
        
        echo -n "."
        sleep 2
        attempt=$((attempt + 1))
    done
    
    print_error "$service_name is not responding after $((max_attempts * 2)) seconds"
    return 1
}

# Function to test API endpoints
test_api_endpoints() {
    print_info "Testing API endpoints..."
    
    # Test health endpoint
    if curl -s -f http://localhost:8000/health > /dev/null; then
        print_status "Health endpoint working"
    else
        print_error "Health endpoint failed"
        return 1
    fi
    
    # Test init-data endpoint
    print_info "Initializing data..."
    init_response=$(curl -s -X POST http://localhost:8000/init-data)
    if echo "$init_response" | grep -q "success"; then
        print_status "Data initialization successful"
    else
        print_error "Data initialization failed"
        return 1
    fi
    
    # Test query endpoint with different personas
    personas=("product_owner" "marketing" "analyst" "user")
    
    for persona in "${personas[@]}"; do
        print_info "Testing $persona persona..."
        response=$(curl -s -X POST "http://localhost:8000/query" \
            -H "Content-Type: application/json" \
            -d "{\"question\": \"What are our quality standards?\", \"persona\": \"$persona\"}")
        
        if echo "$response" | grep -q "persona_used"; then
            print_status "$persona persona working"
        else
            print_error "$persona persona failed"
            return 1
        fi
    done
    
    # Test analytics query
    print_info "Testing analytics capabilities..."
    analytics_response=$(curl -s -X POST "http://localhost:8000/query" \
        -H "Content-Type: application/json" \
        -d '{"question": "Show me the top 3 products by price", "persona": "analyst"}')
    
    if echo "$analytics_response" | grep -q "query_type"; then
        print_status "Analytics capabilities working"
    else
        print_error "Analytics capabilities failed"
        return 1
    fi
}

# Function to test Docker deployment
test_docker_deployment() {
    print_info "Testing Docker deployment..."
    
    # Stop any existing containers
    print_info "Stopping existing containers..."
    docker-compose down --remove-orphans > /dev/null 2>&1 || true
    
    # Build and start services
    print_info "Building Docker containers..."
    if docker-compose build --no-cache > /dev/null 2>&1; then
        print_status "Docker build successful"
    else
        print_error "Docker build failed"
        return 1
    fi
    
    print_info "Starting Docker services..."
    if docker-compose up -d > /dev/null 2>&1; then
        print_status "Docker services started"
    else
        print_error "Failed to start Docker services"
        return 1
    fi
    
    # Wait for services to be ready
    print_info "Waiting for services to be ready..."
    sleep 15
    
    # Check if main service is running
    if check_service "RAG Analytics API" "8000"; then
        print_status "Main service is healthy"
    else
        print_error "Main service failed to start"
        docker-compose logs rag-analytics
        return 1
    fi
}

# Function to test with different profiles
test_profiles() {
    print_info "Testing Docker Compose profiles..."
    
    # Test with cache profile
    print_info "Testing with Redis cache..."
    docker-compose --profile with-cache up -d redis > /dev/null 2>&1
    sleep 5
    
    if docker-compose ps redis | grep -q "Up"; then
        print_status "Redis cache profile working"
    else
        print_warning "Redis cache profile not available"
    fi
    
    # Test monitoring profile (optional)
    print_info "Testing monitoring profile..."
    docker-compose --profile monitoring up -d prometheus > /dev/null 2>&1 || true
    sleep 5
    
    if docker-compose ps prometheus | grep -q "Up"; then
        print_status "Monitoring profile working"
        print_info "Prometheus available at: http://localhost:9090"
    else
        print_warning "Monitoring profile not available (optional)"
    fi
}

# Function to validate configuration
validate_configuration() {
    print_info "Validating configuration..."
    
    # Check required files
    required_files=(
        "requirements.txt"
        "Dockerfile"
        "docker-compose.yml"
        ".env.template"
        "standalone_enhanced_api.py"
        "src/config.py"
    )
    
    for file in "${required_files[@]}"; do
        if [ -f "$file" ]; then
            print_status "Found: $file"
        else
            print_error "Missing: $file"
            return 1
        fi
    done
    
    # Check API key configuration
    if [ -f ".env" ]; then
        if python3 check_api_keys.py | grep -q "✅ Enabled"; then
            print_status "API keys configured"
        else
            print_warning "API keys not configured (will run in fallback mode)"
        fi
    else
        print_warning ".env file not found (will use template)"
        cp .env.template .env
    fi
}

# Function to generate deployment report
generate_report() {
    print_info "Generating deployment report..."
    
    cat > DOCKER_DEPLOYMENT_REPORT.md << EOF
# Docker Deployment Report

Generated on: $(date)

## Deployment Status: ✅ SUCCESS

### Services Status
$(docker-compose ps --format table)

### Service URLs
- **Main API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Ngrok Web Interface**: http://localhost:4040 (if available)

### Docker Images
$(docker images | grep -E "(rag|redis|prometheus|grafana)" || echo "No custom images found")

### Resource Usage
$(docker stats --no-stream --format "table {{.Container}}\t{{.CPUPerc}}\t{{.MemUsage}}" 2>/dev/null || echo "Resource stats not available")

### Available Profiles
- **Basic**: \`docker-compose up -d\`
- **With Cache**: \`docker-compose --profile with-cache up -d\`
- **With Monitoring**: \`docker-compose --profile monitoring up -d\`
- **Full Stack**: \`docker-compose --profile with-cache --profile monitoring up -d\`

### Quick Test Commands
\`\`\`bash
# Health check
curl http://localhost:8000/health

# Test query
curl -X POST "http://localhost:8000/query" \\
  -H "Content-Type: application/json" \\
  -d '{"question": "Test query", "persona": "user"}'

# View logs
docker-compose logs -f rag-analytics
\`\`\`

### Next Steps
1. ✅ Docker deployment working
2. ✅ API endpoints responding
3. ✅ Persona styling functional
4. ✅ Analytics capabilities active
5. 🎯 Ready for production use!

EOF

    print_status "Report generated: DOCKER_DEPLOYMENT_REPORT.md"
}

# Main execution
main() {
    echo ""
    print_info "Starting comprehensive Docker deployment validation..."
    echo ""
    
    # Step 1: Validate configuration
    if validate_configuration; then
        print_status "Configuration validation passed"
    else
        print_error "Configuration validation failed"
        exit 1
    fi
    
    echo ""
    
    # Step 2: Test Docker deployment
    if test_docker_deployment; then
        print_status "Docker deployment test passed"
    else
        print_error "Docker deployment test failed"
        exit 1
    fi
    
    echo ""
    
    # Step 3: Test API endpoints
    if test_api_endpoints; then
        print_status "API endpoint tests passed"
    else
        print_error "API endpoint tests failed"
        exit 1
    fi
    
    echo ""
    
    # Step 4: Test profiles
    test_profiles
    
    echo ""
    
    # Step 5: Generate report
    generate_report
    
    echo ""
    echo "🎉 DOCKER DEPLOYMENT VALIDATION COMPLETE!"
    echo "=========================================="
    print_status "All tests passed successfully"
    print_status "RAG & Analytics System is ready for production"
    echo ""
    print_info "Useful commands:"
    echo "  📊 View logs: docker-compose logs -f"
    echo "  🔄 Restart: docker-compose restart"
    echo "  🛑 Stop: docker-compose down"
    echo "  🔧 Rebuild: docker-compose build --no-cache"
    echo ""
    print_info "Service URLs:"
    echo "  🌐 Main API: http://localhost:8000"
    echo "  📚 API Docs: http://localhost:8000/docs"
    echo "  💾 Health Check: http://localhost:8000/health"
    
    # Check for ngrok
    if curl -s http://localhost:4040/api/tunnels 2>/dev/null | grep -q "public_url"; then
        public_url=$(curl -s http://localhost:4040/api/tunnels | python3 -c "import sys,json; data=json.load(sys.stdin); print(data['tunnels'][0]['public_url'] if data['tunnels'] else 'No tunnel')" 2>/dev/null)
        if [ "$public_url" != "No tunnel" ]; then
            echo "  🌍 Public URL: $public_url"
        fi
    fi
}

# Check for command line options
case "${1:-}" in
    "config")
        validate_configuration
        ;;
    "docker")
        test_docker_deployment
        ;;
    "api")
        test_api_endpoints
        ;;
    "profiles")
        test_profiles
        ;;
    "report")
        generate_report
        ;;
    *)
        main
        ;;
esac
