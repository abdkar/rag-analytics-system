# 🧠 RAG & Analytics System

[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)](https://github.com/your-repo)
[![Tests](https://img.shields.io/badge/Tests-Passing-success)](https://github.com/your-repo)
[![Organization](https://img.shields.io/badge/Organization-Complete-blue)](https://github.com/your-repo)

A sophisticated **Dual-Brain Architecture** system combining **RAG (Retrieval-Augmented Generation)** for semantic queries and **Analytics Processing** for data analysis, featuring **4 distinct personas** for different user experiences.

## 🎯 What This System Does

### **Dual-Brain Architecture**
- **🧠 Librarian Brain**: Handles semantic queries, document retrieval, and knowledge-based questions
- **📊 Data Analyst Brain**: Processes structured data, performs analytics, and generates insights
- **🎭 4 Personas**: Tailored responses for Product Owner, Marketing, Analyst, and General User needs

### **Key Features**
- ✅ **Smart Query Routing**: Automatically detects if your question needs analytics or semantic processing
- ✅ **Multi-Persona Responses**: Get answers styled for your role (technical, business, analytical, or user-friendly)
- ✅ **Anti-Hallucination**: All responses include source attribution and fact verification
- ✅ **Real-time Processing**: Fast responses with structured data and document analysis
- ✅ **Production Ready**: Complete API with Docker deployment and comprehensive testing

---

## 🚀 Quick Start (3 Steps)

### **Step 1: Check System Status**
```bash
# Check if everything is configured
python3 check_api_keys.py
```

### **Step 2: Deploy the System**
```bash
# For production deployment
./deploy.sh

# OR for development/testing
./deploy-dev.sh
```

### check the system
```bash
# Since Docker isn't available, let's use the direct Python method. Let me first check if the server is already running:
curl -s http://localhost:8000/health

# Test the System
python3 tests/final_system_test.py
```

### **Step 3: Test the System**
```bash
# Run comprehensive tests
./run_script.sh testing final_test_report.sh

# OR test specific features
python3 tests/final_system_test.py
```

**🎉 That's it! Your system is running and ready to use.**

---

## 📋 Prerequisites

### **Required**
- **Python 3.8+** with pip
- **Docker & Docker Compose** (for containerized deployment)
- **API Keys** (automatically configured):
  - Google Gemini API key (for LLM functionality)
  - Ngrok auth token (for public access)

### **System Requirements**
- **Memory**: 4GB+ RAM recommended
- **Storage**: 2GB free space
- **Network**: Internet connection for API calls
- **OS**: Linux, macOS, or Windows with WSL

---

## 🎮 How to Use the System

### **1. Web Interface (Easiest)**

After deployment, access the interactive API documentation:

```
🌐 Local Access: http://localhost:8000/docs
🌐 Public Access: https://your-ngrok-url.app/docs
```

**Try these sample queries:**

| Query Type | Example Question | Expected Brain |
|------------|------------------|----------------|
| **Analytics** | "What are the top 5 products by revenue?" | 📊 Data Analyst |
| **Semantic** | "What are the business rules for pricing?" | 🧠 Librarian |
| **Mixed** | "How do pricing rules affect our top products?" | 🔄 Both Brains |

### **2. API Endpoints**

#### **Main Query Endpoint**
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What are the pricing rules for premium products?",
    "persona": "user"
  }'| jq
```

#### **Available Personas**
- `"product_owner"` - Technical architecture and performance focus
- `"marketing"` - Business impact and conversion strategies  
- `"analyst"` - Data-driven insights with metrics
- `"user"` - Simple, user-friendly explanations

#### **Other Endpoints**
```bash
# Health check
curl http://localhost:8000/health

# Initialize data (if needed)
curl -X POST http://localhost:8000/init-data

# Query routing test
curl -X POST http://localhost:8000/route \
  -H "Content-Type: application/json" \
  -d '{"question": "your question here"}'
```

### **3. Python Integration**

```python
import requests

# Query the system
response = requests.post("http://localhost:8000/query", json={
    "question": "What are the revenue trends by country?",
    "persona": "analyst"
})

result = response.json()
print(f"Answer: {result['answer']}")
print(f"Query Type: {result['detected_query_type']}")
print(f"Persona: {result['persona_used']}")
print(f"Method: {result['method']}")
print(f"Data: {result.get('data', [])}")
```

---

## 🧪 Testing Guide

### **Quick System Test**
```bash
# Comprehensive system validation
./run_script.sh testing final_test_report.sh
```

### **README Example Validation**
```bash
# Test all README examples work correctly
python3 scripts/validation/simple_readme_test.py

# Or run comprehensive validation
python3 scripts/validation/readme_validator.py
```

### **Specific Feature Tests**

#### **Test 1: Basic Functionality**
```bash
python3 tests/final_system_test.py
```
**Expected**: All endpoints working, both brains responding, persona styling active

#### **Test 2: Persona Differences**
```bash
python3 tests/test_persona_styling.py
```
**Expected**: Clear differences between personas for the same question

#### **Test 3: Anti-Hallucination**
```bash
python3 tests/test_hallucination_prevention.py
```
**Expected**: All responses include source attribution, no made-up facts

#### **Test 4: Analytics vs Semantic Routing**
```bash
python3 tests/ask_5_questions.py
```
**Expected**: Questions correctly routed to appropriate brain

### **Interactive Demo**
```bash
# Run the 4-question demo
python3 scripts/demo_4_questions.py

# Compare persona responses
python3 scripts/persona_comparison.py
```

---

## 📊 Sample Data & Queries

### **What Data is Available**

#### **Structured Data (Analytics)**
- **Products**: 20 products with pricing, stock, revenue data
- **Categories**: Electronics, Furniture, Appliances
- **Regions**: USA, Canada, UK
- **Metrics**: Revenue, sales volume, pricing, inventory

#### **Unstructured Data (Semantic)**
- **Business Rules**: Pricing policies, discount rules
- **Documentation**: Product guidelines, business processes
- **Knowledge Base**: Company policies and procedures

### **Sample Analytics Questions**
```bash
# Revenue Analysis
"What are the top 5 products by revenue?"
"Which country generates the most revenue?"
"What's the average price by category?"

# Inventory Management  
"Which products are low in stock?"
"What's the total inventory value?"
"Which supplier has the most products?"

# Performance Metrics
"What's the revenue per product in Electronics?"
"Which segment has the highest sales volume?"
"What are the profit margins by category?"
```

### **Sample Semantic Questions**
```bash
# Business Rules
"What are the pricing rules for premium products?"
"How do we handle bulk discounts?"
"What are the return policies?"

# Process Questions
"How should we onboard new suppliers?"
"What are the quality standards for products?"
"How do we handle customer complaints?"

# Strategic Questions
"What factors should influence pricing decisions?"
"How do we maintain competitive advantage?"
"What are the key success metrics?"
```

---

## 🎭 Persona Response Examples

### **Same Question, Different Personas**

**Question**: "What are the top 3 products by revenue?"

#### **📊 Analyst Persona**
```
Based on sales data analysis:

TOP 3 REVENUE PERFORMERS:
1. Laptop Budget (Canada): $76,999.00 (110 units)
2. Smartphone Galaxy (USA): $76,499.15 (85 units) 
3. Laptop Pro X1 (USA): $58,499.55 (45 units)

KEY INSIGHTS:
• Budget laptops show highest volume-driven revenue
• Premium smartphones demonstrate strong per-unit value
• Geographic distribution: 2 USA, 1 Canada products

PERFORMANCE METRICS:
• Average revenue per product: $70,665.90
• Combined revenue share: 42% of total
• Price range: $699.99 - $1,299.99
```

#### **🎯 Marketing Persona**
```
🚀 TOP REVENUE CHAMPIONS - MARKETING INSIGHTS:

💰 REVENUE LEADERS:
1. Laptop Budget → $76,999 (High-volume success!)
2. Smartphone Galaxy → $76,499 (Premium positioning wins)
3. Laptop Pro X1 → $58,499 (Quality premium strategy)

🎯 MARKETING OPPORTUNITIES:
• Budget laptops prove volume strategy effectiveness
• Smartphone Galaxy shows premium brand strength
• Cross-sell opportunity: laptop accessories

📈 CONVERSION INSIGHTS:
• Budget segment drives 36% higher volume
• Premium pricing sustainable in smartphone category
• Geographic expansion potential in Canada market
```

#### **👤 User Persona**
```
Here are your top 3 best-selling products:

🥇 **Laptop Budget** - $76,999 total sales
   → Great value laptop that customers love

🥈 **Smartphone Galaxy** - $76,499 total sales  
   → Premium smartphone with excellent features

🥉 **Laptop Pro X1** - $58,499 total sales
   → High-performance laptop for professionals

These three products make up nearly half of your total revenue, showing they're really popular with customers!
```

---

## 🔧 Advanced Configuration

### **Environment Management**

#### **Switch Environments**
```bash
# Switch to development (with debug logging)
./switch_env.sh development

# Switch to production (optimized)
./switch_env.sh production

# Reset to clean template
./switch_env.sh template
```

#### **Validate Configuration**
```bash
# Quick API key check
./run_script.sh validation validate_api_keys.sh

# Full deployment readiness
./run_script.sh validation check_deployment_ready.sh

# Detailed status
python3 check_api_keys.py
```

### **Docker Deployment Options**

#### **Standard Production**
```bash
docker-compose up -d
```

#### **Development with Hot Reload**
```bash
docker-compose -f docker-compose.yml -f config/docker/docker-compose.dev.yml up -d
```

#### **Optimized Production Build**
```bash
docker build -f config/docker/Dockerfile.optimized -t rag-analytics:optimized .
```

### **Data Customization**

#### **Replace Sample Data**
```bash
# Replace products data
cp your_products.csv data/products.csv

# Replace business rules
cp your_rules.md data/rules.md

# Restart system to reload
./deploy.sh
```

#### **Supported Data Formats**
- **CSV**: For structured analytics data
- **Markdown**: For unstructured knowledge documents
- **JSON**: For configuration and metadata

---

## 🛠️ Troubleshooting

### **Common Issues**

#### **"LLM Capabilities Disabled"**
```bash
# Check API keys
python3 check_api_keys.py

# Verify Gemini API key is set
grep GEMINI_API_KEY .env
```

#### **"Port 8000 already in use"**
```bash
# Kill existing process
sudo lsof -ti:8000 | xargs kill -9

# Or use different port
PORT=8001 ./deploy.sh
```

#### **"Docker compose not found"**
```bash
# Install Docker Compose
sudo apt install docker-compose

# Or use Docker Compose V2
docker compose up -d
```

#### **"No response from API"**
```bash
# Check service status
curl http://localhost:8000/health

# Check logs
docker-compose logs rag-analytics

# Restart services
./deploy.sh
```

### **Performance Optimization**

#### **For Large Datasets**
- Increase Docker memory allocation
- Use optimized Dockerfile for production
- Enable data caching in configuration

#### **For High Traffic**
- Scale workers in production environment
- Use load balancer configuration
- Monitor with included Prometheus setup

---

## 📚 API Reference

### **Query Endpoint**
```
POST /query
```

**Request Body:**
```json
{
  "question": "string (required)",
  "persona": "string (optional: product_owner|marketing|analyst|user)"
}
```

**Response:**
```json
{
  "question_asked": "string",
  "persona_used": "string",
  "detected_query_type": "string (analytics|semantic)",
  "routing_reasoning": "string",
  "answer": "string",
  "data": ["array of results"],
  "method": "string",
  "system_status": "string"
}
```

### **Route Testing Endpoint**
```
POST /route
```

**Request Body:**
```json
{
  "question": "string (required)",
  "persona": "string (optional)"
}
```

**Response:**
```json
{
  "question_asked": "string",
  "persona_used": "string", 
  "detected_query_type": "string (analytics|semantic)",
  "routing_reasoning": "string",
  "status": "routed_only"
}
```

### **System Endpoints**
```
GET /                 # Service information
GET /health          # Health check
POST /init-data      # Initialize/reload data
GET /docs            # Interactive API documentation
```

---

## 🎯 Use Cases

### **Business Intelligence**
- Revenue analysis and reporting
- Product performance metrics
- Market segmentation insights
- Inventory optimization

### **Knowledge Management**
- Document search and retrieval
- Policy and procedure queries
- Training and onboarding support
- Compliance and regulatory guidance

### **Customer Support**
- Product information queries
- Technical documentation access
- Troubleshooting guidance
- Feature explanations

### **Strategic Planning**
- Market analysis and trends
- Competitive intelligence
- Performance benchmarking
- Decision support

---

## 📁 Project Structure

```
RAG-Analytics-System/
├── 🔧 Core Application
│   ├── standalone_enhanced_api.py    # Main FastAPI application
│   ├── check_api_keys.py             # Configuration validator
│   └── requirements.txt              # Python dependencies
│
├── ⚙️ Configuration
│   ├── .env                          # Active configuration
│   └── config/
│       ├── environments/             # Environment configs
│       └── docker/                   # Docker configurations
│
├── 🚀 Deployment
│   ├── deploy.sh                     # Production deployment
│   ├── deploy-dev.sh                 # Development deployment
│   ├── switch_env.sh                 # Environment switching
│   └── run_script.sh                 # Script access helper
│
├── 🧠 Source Code
│   └── src/
│       ├── config.py                 # Environment management
│       └── data_stores/              # Core processing modules
│
├── 📊 Data & Tests
│   ├── data/                         # Sample data files
│   └── tests/                        # Comprehensive test suite
│
├── 📂 Organized Scripts
│   └── scripts/
│       ├── validation/               # Validation scripts
│       ├── testing/                  # Testing scripts
│       └── utilities/                # Utility scripts
│
└── 📦 Archive
    └── old_ver/                      # Archived files
```

---

## ✨ What Makes This System Special

### **🧠 Dual-Brain Intelligence**
Unlike simple chatbots, this system has specialized "brains" for different types of thinking:
- **Analytical Brain**: Processes numbers, calculates metrics, finds patterns
- **Semantic Brain**: Understands context, retrieves knowledge, reasons about concepts

### **🎭 Adaptive Personas**
The same answer delivered in 4 different styles:
- **Technical** (Product Owner): Architecture and performance details
- **Business** (Marketing): Impact and opportunities
- **Analytical** (Analyst): Data and metrics focus  
- **Simple** (User): Clear and friendly explanations

### **🔍 Anti-Hallucination Design**
Every response includes:
- Source attribution
- Confidence levels
- Fact verification
- Clear data lineage

### **🚀 Production Ready**
Complete enterprise deployment with:
- Docker containerization
- Environment management
- Comprehensive testing
- Monitoring and logging

### **✅ Validated Documentation**
All README examples are automatically tested:
- Endpoint functionality verification
- Response format validation
- API compatibility checking
- User experience validation

---

## 🎉 Ready to Explore?

### **Quick Demo Commands**
```bash
# 1. Start the system
./deploy.sh

# 2. Run interactive demo
python3 scripts/demo_4_questions.py

# 3. Compare personas
python3 scripts/persona_comparison.py

# 4. Test everything
./run_script.sh testing final_test_report.sh
```

### **First Questions to Try**
1. **"What are the top 5 products by revenue?"** (Analytics)
2. **"What are the pricing rules for electronics?"** (Semantic)
3. **"How do our pricing strategies affect sales performance?"** (Hybrid)
4. **"Tell me about our business model"** (Knowledge)

---

## 📞 Support & Documentation

- **📖 Full Documentation**: `docs/README.md`
- **🔧 Configuration Guide**: `config/README.md`
- **🧪 Testing Guide**: `scripts/README.md`
- **📊 Performance Reports**: Generated after running tests

**Need help?** All scripts include built-in help:
```bash
./run_script.sh                    # See all available tools
./switch_env.sh                    # Environment options
python3 check_api_keys.py          # Configuration status
```

---

**🎯 Built for Intelligence, Designed for Simplicity, Ready for Production.**

**📊 System Status: ✅ Production Ready | 📚 Documentation: ✅ Complete | 🧪 Testing: ✅ Validated**

**Start exploring your RAG & Analytics system today! 🚀**
