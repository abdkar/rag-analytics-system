# Enhanced script to run the FastAPI app locally with full RAG & Analytics functionality

from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import sys
import os
from pathlib import Path

# Add src to path for imports
sys.path.append(str(Path(__file__).parent))

# Try to import enhanced functionality
try:
    from src.data_stores.enhanced_data_manager import EnhancedDataManager
    enhanced_data_manager = EnhancedDataManager()
    ENHANCED_MODE = True
    print("✅ Enhanced mode: Full RAG & Analytics functionality loaded")
except Exception as e:
    ENHANCED_MODE = False
    print(f"⚠️  Fallback mode: {e}")

# FastAPI app initialization
app = FastAPI(
    title="RAG & Analytics API (Local)",
    description="Local RAG & Analytics System with Dual-Brain Architecture",
    version="1.0.0"
)

class QueryModel(BaseModel):
    question: str
    persona: str = "user"

@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "RAG & Analytics Service is running (Local Mode)",
        "enhanced_mode": ENHANCED_MODE,
        "status": "healthy"
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    if ENHANCED_MODE:
        system_status = enhanced_data_manager.get_system_status()
        return {
            **system_status,
            "status": "healthy",
            "service": "RAG & Analytics API (Local)"
        }
    else:
        return {
            "status": "healthy",
            "service": "RAG & Analytics API (Local)",
            "enhanced_mode": False,
            "message": "Running in fallback mode"
        }

@app.post("/initialize")
async def initialize_data():
    """Initialize data stores"""
    if ENHANCED_MODE:
        results = await enhanced_data_manager.initialize_all_stores()
        return {
            "message": "Data initialization completed",
            "results": results
        }
    else:
        return {"error": "Enhanced mode not available"}

@app.post("/query")
async def handle_query(query: QueryModel):
    """Enhanced query endpoint"""
    if ENHANCED_MODE:
        # Use enhanced processing
        result = await enhanced_data_manager.process_query(query.question, query.persona)
        return result
    else:
        # Fallback mode - simple routing
        question_lower = query.question.lower()
        analytics_keywords = ["turnover", "total", "sum", "average", "mean", "group by", "segment", "country"]
        
        query_type = "analytics" if any(kw in question_lower for kw in analytics_keywords) else "semantic"
        
        return {
            "question_asked": query.question,
            "persona": query.persona,
            "detected_query_type": query_type,
            "routing_reasoning": f"Detected as {query_type} based on keywords",
            "status": "fallback_mode",
            "message": "Running in fallback mode - limited functionality"
        }

@app.post("/route")
async def route_query(query: QueryModel):
    """Query routing endpoint"""
    if ENHANCED_MODE:
        query_type, reasoning = enhanced_data_manager.classify_query(query.question)
        return {
            "question": query.question,
            "detected_query_type": query_type,
            "routing_reasoning": reasoning,
            "status": "routed_only"
        }
    else:
        # Fallback routing
        question_lower = query.question.lower()
        analytics_keywords = ["turnover", "total", "sum", "average", "mean", "group by", "segment", "country"]
        
        query_type = "analytics" if any(kw in question_lower for kw in analytics_keywords) else "semantic"
        reasoning = f"Fallback mode: Detected as {query_type} based on keyword matching"
        
        return {
            "question": query.question,
            "detected_query_type": query_type,
            "routing_reasoning": reasoning,
            "status": "routed_only"
        }

if __name__ == "__main__":
    print("🚀 Starting RAG & Analytics API (Local Mode)")
    print(f"Enhanced Mode: {ENHANCED_MODE}")
    print("📡 Available endpoints:")
    print("  • GET  /          - Root endpoint")
    print("  • GET  /health    - Health check")
    print("  • POST /initialize - Initialize data stores")
    print("  • POST /query     - Submit queries")
    print("  • POST /route     - Query routing only")
    print("  • GET  /docs      - API documentation")
    
    uvicorn.run(
        "run_local:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
