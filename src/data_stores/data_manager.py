"""
Data Ingestion Manager

This module coordinates the loading and initialization of both analytical and vector stores.
It provides a unified interface for data ingestion and status checking.
"""

import logging
from typing import Dict, Any, Tuple
from pathlib import Path

from .analytical_store import analytical_store
from .simple_vector_store import vector_store

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataIngestionManager:
    """
    Manages the complete data ingestion pipeline for both structured and unstructured data.
    """
    
    def __init__(self):
        """Initialize the data ingestion manager."""
        self.analytical_store = analytical_store
        self.vector_store = vector_store
        self.is_initialized = False
        
    async def initialize_all_stores(self) -> Dict[str, Any]:
        """
        Initialize both analytical and vector stores.
        
        Returns:
            Dict: Status report of initialization process
        """
        logger.info("Starting data ingestion pipeline...")
        
        results = {
            "analytical_store": {"status": "pending", "error": None},
            "vector_store": {"status": "pending", "error": None},
            "overall_status": "pending"
        }
        
        # Initialize Analytical Store (Part A: Structured Data)
        try:
            logger.info("Loading structured data (products.csv)...")
            analytical_success = self.analytical_store.load_data()
            
            if analytical_success:
                results["analytical_store"]["status"] = "success"
                results["analytical_store"]["info"] = self.analytical_store.get_data_info()
                logger.info("✅ Analytical store loaded successfully")
            else:
                results["analytical_store"]["status"] = "failed"
                results["analytical_store"]["error"] = "Failed to load CSV data"
                logger.error("❌ Failed to load analytical store")
                
        except Exception as e:
            results["analytical_store"]["status"] = "failed"
            results["analytical_store"]["error"] = str(e)
            logger.error(f"❌ Analytical store error: {str(e)}")
        
        # Initialize Vector Store (Part B: Unstructured Data)
        try:
            logger.info("Loading unstructured data (rules.md)...")
            vector_success = self.vector_store.load_data()
            
            if vector_success:
                results["vector_store"]["status"] = "success"
                results["vector_store"]["info"] = self.vector_store.get_collection_info()
                logger.info("✅ Vector store loaded successfully")
            else:
                results["vector_store"]["status"] = "failed"
                results["vector_store"]["error"] = "Failed to load markdown data"
                logger.error("❌ Failed to load vector store")
                
        except Exception as e:
            results["vector_store"]["status"] = "failed"
            results["vector_store"]["error"] = str(e)
            logger.error(f"❌ Vector store error: {str(e)}")
        
        # Determine overall status
        analytical_ok = results["analytical_store"]["status"] == "success"
        vector_ok = results["vector_store"]["status"] == "success"
        
        if analytical_ok and vector_ok:
            results["overall_status"] = "success"
            self.is_initialized = True
            logger.info("🎉 Data ingestion pipeline completed successfully!")
        elif analytical_ok or vector_ok:
            results["overall_status"] = "partial"
            logger.warning("⚠️ Data ingestion completed with some failures")
        else:
            results["overall_status"] = "failed"
            logger.error("💥 Data ingestion pipeline failed completely")
        
        return results
    
    def get_system_status(self) -> Dict[str, Any]:
        """
        Get current status of all data stores.
        
        Returns:
            Dict: System status information
        """
        return {
            "is_initialized": self.is_initialized,
            "analytical_store": {
                "is_loaded": self.analytical_store.is_loaded,
                "info": self.analytical_store.get_data_info() if self.analytical_store.is_loaded else None
            },
            "vector_store": {
                "is_loaded": self.vector_store.is_loaded,
                "info": self.vector_store.get_collection_info() if self.vector_store.is_loaded else None
            }
        }
    
    def route_query(self, question: str) -> Tuple[str, str]:
        """
        Route a query to the appropriate data store based on content analysis.
        
        Args:
            question (str): The user's question
            
        Returns:
            Tuple[str, str]: (query_type, reasoning)
        """
        question_lower = question.lower()
        
        # Check for analytics keywords
        analytics_detected = self.analytical_store.detect_analytics_keywords(question)
        semantic_detected = self.vector_store.detect_semantic_keywords(question)
        
        if analytics_detected and not semantic_detected:
            return "analytics", "Contains analytical keywords like sum, total, average, group by"
        elif semantic_detected and not analytics_detected:
            return "semantic", "Contains semantic keywords like rule, policy, explain, how to"
        elif analytics_detected and semantic_detected:
            # Both detected - prioritize based on stronger indicators
            strong_analytics = any(word in question_lower for word in 
                                 ['total', 'sum', 'average', 'count', 'revenue', 'turnover'])
            if strong_analytics:
                return "analytics", "Strong analytical indicators present despite semantic keywords"
            else:
                return "semantic", "Semantic indicators stronger than analytical ones"
        else:
            # Neither strongly detected - use fallback logic
            if any(word in question_lower for word in ['what', 'how', 'explain', 'tell me']):
                return "semantic", "General question pattern suggests semantic search"
            else:
                return "analytics", "Default to analytics for data-oriented queries"

# Initialize global instance
data_manager = DataIngestionManager()
