# FastAPI RAG & Analytics Service
# Main application file - Enhanced with dual-brain architecture

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import sys
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add src to path for imports
sys.path.append(str(Path(__file__).parent / "src"))

# Import enhanced data manager
from data_stores.enhanced_data_manager import EnhancedDataManager

# Initialize enhanced data manager with API key from environment
gemini_api_key = os.getenv("GEMINI_API_KEY")
enhanced_data_manager = EnhancedDataManager(gemini_api_key=gemini_api_key)

# Define the structure of the incoming request data
class QueryModel(BaseModel):
    question: str
    persona: str

# Create the FastAPI application
app = FastAPI(
    title="RAG & Analytics API",
    description="A hybrid query routing service that detects analytics vs semantic queries",
    version="1.0.0"
)

@app.get("/")
def read_root():
    """Root endpoint - health check"""
    return {
        "message": "RAG & Analytics Service is running",
        "status": "healthy",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    system_status = enhanced_data_manager.get_system_status()
    return {
        "status": "healthy", 
        "service": "RAG & Analytics API",
        "endpoints": ["/", "/health", "/query", "/docs", "/init-data"],
        "data_stores": {
            "analytical_store": system_status["analytical_store"]["is_loaded"],
            "vector_store": system_status["vector_store"]["is_loaded"],
            "system_initialized": system_status["is_initialized"]
        }
    }

@app.post("/init-data")
async def initialize_data():
    """Initialize both data stores"""
    results = await enhanced_data_manager.initialize_all_stores()
    return {
        "message": "Data initialization completed",
        "results": results
    }

@app.post("/query")
async def handle_query(query: QueryModel):
    """
    Main query endpoint that processes requests through the enhanced pipeline.
    
    Args:
        query (QueryModel): Contains question and persona
        
    Returns:
        dict: Complete query response with results
    """
    print(f"Received question: '{query.question}'")
    print(f"Received persona: '{query.persona}'")

    # Process the query through the enhanced pipeline
    result = await enhanced_data_manager.process_query(query.question, query.persona)
    
    print(f"Query processed - Type: {result.get('detected_query_type', 'unknown')}")
    
    return result

@app.post("/route")
async def route_query_only(query: QueryModel):
    """
    Test endpoint that only routes queries without processing them.
    
    Args:
        query (QueryModel): Contains question and persona
        
    Returns:
        dict: Query routing information
    """
    query_type, reasoning = enhanced_data_manager.route_query(query.question)
    
    return {
        "question_asked": query.question,
        "persona_used": query.persona,
        "detected_query_type": query_type,
        "routing_reasoning": reasoning,
        "status": "routed_only"
    }

# Local development server
if __name__ == "__main__":
    print("🚀 Starting RAG & Analytics API...")
    print("📍 Local access: http://localhost:8000")
    print("📖 Interactive docs: http://localhost:8000/docs")
    print("🔗 Health check: http://localhost:8000/health")
    print("=" * 50)
    
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8000,
        reload=True  # Auto-reload on file changes during development
    )