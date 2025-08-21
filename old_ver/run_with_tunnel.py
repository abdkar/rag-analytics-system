# Simple script to run FastAPI with alternative tunneling (no signup required)

from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import subprocess
import threading
import time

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
    return {"message": "RAG & Analytics Service is running."}

def start_tunnel():
    """Start localtunnel in a separate thread"""
    time.sleep(3)  # Wait for FastAPI to start
    try:
        # Install localtunnel if not installed
        subprocess.run(["npm", "install", "-g", "localtunnel"], check=True)
        # Start tunnel
        result = subprocess.run(["lt", "--port", "8000"], capture_output=True, text=True)
        print(f"Tunnel URL: {result.stdout}")
    except Exception as e:
        print(f"Could not start tunnel: {e}")
        print("Your app is running locally at: http://localhost:8000")

if __name__ == "__main__":
    print("Starting FastAPI application...")
    print("Local access: http://localhost:8000")
    print("Interactive docs: http://localhost:8000/docs")
    
    # Start tunnel in background (optional - requires npm)
    # tunnel_thread = threading.Thread(target=start_tunnel)
    # tunnel_thread.daemon = True
    # tunnel_thread.start()
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
