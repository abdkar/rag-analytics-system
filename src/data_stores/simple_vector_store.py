"""
Simple Vector Store for Testing
"""

import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleVectorStore:
    """Simple vector store for testing purposes"""
    
    def __init__(self):
        self.is_loaded = False
        self.chunks = []
    
    def load_data(self) -> bool:
        """Load data (simplified version)"""
        try:
            logger.info("Loading vector data...")
            # Simulate loading
            self.chunks = ["Sample rule chunk 1", "Sample rule chunk 2"]
            self.is_loaded = True
            return True
        except Exception as e:
            logger.error(f"Error: {e}")
            return False
    
    def semantic_search(self, query: str, top_k: int = 5):
        """Simple semantic search"""
        if not self.is_loaded:
            return []
        return [{"text": chunk, "similarity_score": 0.8} for chunk in self.chunks[:top_k]]
    
    def detect_semantic_keywords(self, query: str) -> bool:
        """Detect semantic keywords"""
        semantic_keywords = ['rule', 'policy', 'guideline', 'how to', 'what is', 'explain']
        return any(keyword in query.lower() for keyword in semantic_keywords)
    
    def get_collection_info(self):
        """Get collection info"""
        return {
            "total_chunks": len(self.chunks),
            "is_loaded": self.is_loaded
        }

# Initialize global instance
vector_store = SimpleVectorStore()
