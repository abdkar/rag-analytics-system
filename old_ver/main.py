# FastAPI application with hybrid query routing

# Import libraries and set up the application
from fastapi import FastAPI
from pydantic import BaseModel
import nest_asyncio
from pyngrok import ngrok
import uvicorn

# Define the structure of the incoming request data
class QueryModel(BaseModel):
    question: str
    persona: str

# Create the FastAPI application
app = FastAPI()


# --- NEW: Hybrid Router Logic ---
ANALYTICS_KEYWORDS = ["turnover", "total", "sum", "average", "mean", "group by", "segment", "country"]

def detect_query_type(question: str) -> str:
    """Detects if a question is 'analytics' or 'semantic' based on keywords."""
    question_lower = question.lower()
    for keyword in ANALYTICS_KEYWORDS:
        if keyword in question_lower:
            return "analytics"
    return "semantic"
# --- End of New Section ---


@app.post("/query")
async def handle_query(query: QueryModel):
    """
    This endpoint now detects the query type and returns it.
    """
    print(f"Received question: '{query.question}'")
    print(f"Received persona: '{query.persona}'")

    # --- NEW: Use the router to detect the query type ---
    query_type = detect_query_type(query.question)
    print(f"Detected query type: {query_type}")
    # --- End of New Section ---


    # The response now includes the detected query type
    return {
        "question_asked": query.question,
        "persona_used": query.persona,
        "detected_query_type": query_type
    }

@app.get("/")
def read_root():
    return {"message": "RAG & Analytics Service is running."}

# 3. Run the app with uvicorn and ngrok
if __name__ == "__main__":
    try:
        nest_asyncio.apply()
        public_url = ngrok.connect("8000")  # Fix: Pass port as string
        print(f"✅ Your FastAPI app is running on: {public_url}")
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        print(f"❌ Error starting the application: {e}")
        print("💡 Try running with: python run_local.py for local testing")