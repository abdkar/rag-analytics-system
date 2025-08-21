# Enhanced script to run the FastAPI app locally with full RAG & Analytics functionality

from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import sys
import os
from pathlib import Path

# Add src to path for imports  
sys.path.append(str(Path(__file__).parent / "src"))

# Import enhanced data manager
try:
    from data_stores.enhanced_data_manager import EnhancedDataManager
    enhanced_data_manager = EnhancedDataManager()
    ENHANCED_MODE = True
    print("✅ Enhanced mode: Using dual-brain architecture")
except Exception as e:
    ENHANCED_MODE = False
    print(f"⚠️  Fallback mode: {e}")

# Define the structure of the incoming request data
class QueryModel(BaseModel):
    question: str
    persona: str

# Create the FastAPI application
app = FastAPI(
    title="RAG & Analytics API (Local)",
    description="Enhanced RAG & Analytics API running locally",
    version="1.0.0"
)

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
            "status": "healthy",
            "service": "RAG & Analytics API (Local)",
            "enhanced_mode": True,
            "system_initialized": system_status["is_initialized"],
            "analytics_capability": system_status["capabilities"]["analytics_queries"],
            "semantic_capability": system_status["capabilities"]["semantic_search"]
        }
    else:
        return {
            "status": "healthy",
            "service": "RAG & Analytics API (Local)",
            "enhanced_mode": False,
            "message": "Running in fallback mode"
        }

@app.post("/init-data")
async def initialize_data():
    """Initialize data stores"""
    if not ENHANCED_MODE:
        return {"error": "Enhanced mode not available"}
    
    results = await enhanced_data_manager.initialize_all_stores()
    return {
        "message": "Data initialization completed",
        "results": results
    }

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
            "persona_used": query.persona,
            "detected_query_type": query_type,
            "answer": f"Fallback response for {query_type} query: {query.question}",
            "mode": "fallback"
        }

@app.post("/route")
async def route_query_only(query: QueryModel):
    """Query routing test endpoint"""
    if ENHANCED_MODE:
        query_type, reasoning = enhanced_data_manager.route_query(query.question)
        return {
            "question_asked": query.question,
            "persona_used": query.persona,
            "detected_query_type": query_type,
            "routing_reasoning": reasoning,
            "status": "routed_only"
        }
    else:
        return {"error": "Enhanced mode not available"}

if __name__ == "__main__":
    print("🚀 Starting Enhanced RAG & Analytics API (Local)...")
    print("📍 Local access: http://localhost:8000")
    print("📖 Interactive docs: http://localhost:8000/docs")
    print("🔗 Health check: http://localhost:8000/health")
    if ENHANCED_MODE:
        print("🧠 Enhanced mode: Dual-brain architecture active")
    else:
        print("⚠️  Fallback mode: Basic routing only")
    print("=" * 50)
    
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8000,
        log_level="info"
    )
