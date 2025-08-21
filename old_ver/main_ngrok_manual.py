# FastAPI application with ngrok - manual tunnel approach

from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import os

# Define the structure of the incoming request data
class QueryModel(BaseModel):
    question: str
    persona: str

# Create the FastAPI application
app = FastAPI()

# --- Hybrid Router Logic ---
ANALYTICS_KEYWORDS = ["turnover", "total", "sum", "average", "mean", "group by", "segment", "country"]

def detect_query_type(question: str) -> str:
    """Detects if a question is 'analytics' or 'semantic' based on keywords."""
    question_lower = question.lower()
    for keyword in ANALYTICS_KEYWORDS:
        if keyword in question_lower:
            return "analytics"
    return "semantic"

@app.post("/query")
async def handle_query(query: QueryModel):
    """
    This endpoint now detects the query type and returns it.
    """
    print(f"Received question: '{query.question}'")
    print(f"Received persona: '{query.persona}'")

    # Use the router to detect the query type
    query_type = detect_query_type(query.question)
    print(f"Detected query type: {query_type}")

    # The response now includes the detected query type
    return {
        "question_asked": query.question,
        "persona_used": query.persona,
        "detected_query_type": query_type
    }

@app.get("/")
def read_root():
    return {"message": "RAG & Analytics Service is running with ngrok tunnel."}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "RAG & Analytics API"}

if __name__ == "__main__":
    print("🚀 Starting FastAPI application...")
    print("📍 Local access: http://localhost:8000")
    print("📖 Interactive docs: http://localhost:8000/docs")
    print("🌐 After starting, run 'ngrok http 8000' in another terminal for external access")
    print("=" * 60)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
