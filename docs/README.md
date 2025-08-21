# RAG & Analytics API

A FastAPI service that detects whether queries are analytics-focused or semantic-focused.

## 📁 Project Structure

```
APP/
├── main.py                    # Main FastAPI application (clean version)
├── run_local.py              # Local development server  
├── start_ngrok_simple.sh     # Script to run with ngrok tunnel
├── requirements.txt          # Python dependencies
└── old_ver/                  # Archive of old file versions
    ├── main.py               # Original main with pyngrok integration  
    ├── main_ngrok_manual.py   # Manual ngrok approach
    ├── run_with_tunnel.py     # Alternative tunnel solution
    └── start_with_ngrok.sh    # Earlier ngrok script
```

## 🚀 How to Run

### Option 1: Local Development (Recommended)
```bash
# Run locally on http://localhost:8000
python run_local.py
```

### Option 2: With External Access (ngrok)
```bash
# Run with public URL access
./start_ngrok_simple.sh
```

### Option 3: Simple Main App
```bash
# Run the main application file
python main.py
```

## 📚 API Endpoints

- **GET /** - Health check
- **GET /health** - Detailed health status  
- **POST /query** - Main query processing endpoint
- **GET /docs** - Interactive API documentation

## 🧪 Example Usage

```bash
# Test analytics query
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the total turnover?", "persona": "analyst"}'

# Test semantic query  
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "Tell me about our services", "persona": "customer"}'
```

## 🔧 Dependencies

Install requirements:
```bash
pip install -r requirements.txt
```

Main dependencies:
- FastAPI
- Uvicorn
- Pydantic
- pyngrok (for external access)
- nest-asyncio (for ngrok integration)

## 📝 Query Type Detection

The system automatically detects query types based on keywords:

**Analytics Keywords:** turnover, total, sum, average, mean, group by, segment, country, sales, revenue, profit, count, statistics

**Detection Logic:**
- If query contains analytics keywords → `"analytics"`
- Otherwise → `"semantic"`
