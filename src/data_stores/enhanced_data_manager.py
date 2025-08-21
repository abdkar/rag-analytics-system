"""
Enhanced Data Manager - The Main Brain 🧠

This module coordinates the complete RAG & Analytics system:
1. Smart query routing (analytics vs semantic) 
2. Processing delegation to specialized mini-brains
3. Response formatting and error handling
"""

import os
import logging
from typing import Dict, Any, Tuple
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from .analytical_store import analytical_store
from .simple_rag_processor import rag_processor
from .simple_analytics_processor import analytics_processor

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EnhancedDataManager:
    """
    The Main Brain: Routes queries and coordinates specialized processors
    """
    
    def __init__(self, gemini_api_key: str = None):
        """
        Initialize the enhanced data manager.
        
        Args:
            gemini_api_key (str, optional): Optional Gemini API key for LLM features
        """
        self.analytical_store = analytical_store
        self.rag_processor = rag_processor
        self.analytics_processor = analytics_processor
        self.is_initialized = False
        
        # Initialize processors with API key
        if gemini_api_key:
            self.rag_processor.api_key = gemini_api_key
            self.analytics_processor.api_key = gemini_api_key
            logger.info("Initialized with Gemini API key")
        else:
            logger.info("Initialized without Gemini API key - using fallback methods")
        
    async def initialize_all_stores(self) -> Dict[str, Any]:
        """
        Initialize all data stores and processors.
        
        Returns:
            Dict: Status report of initialization process
        """
        logger.info("🧠 Starting enhanced data ingestion pipeline...")
        
        results = {
            "analytical_store": {"status": "pending", "error": None},
            "rag_processor": {"status": "pending", "error": None},
            "analytics_processor": {"status": "pending", "error": None},
            "overall_status": "pending"
        }
        
        # Step 1: Initialize Analytical Store (structured data)
        try:
            logger.info("📊 Loading structured data (products.csv)...")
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
        
        # Step 2: Initialize RAG Processor (semantic queries)
        try:
            logger.info("📚 Loading unstructured data for RAG (rules.md)...")
            rag_success = self.rag_processor.load_data()
            
            if rag_success:
                results["rag_processor"]["status"] = "success"
                results["rag_processor"]["info"] = self.rag_processor.get_collection_info()
                logger.info("✅ RAG processor loaded successfully")
            else:
                results["rag_processor"]["status"] = "failed"
                results["rag_processor"]["error"] = "Failed to load RAG data"
                logger.error("❌ Failed to load RAG processor")
                
        except Exception as e:
            results["rag_processor"]["status"] = "failed"
            results["rag_processor"]["error"] = str(e)
            logger.error(f"❌ RAG processor error: {str(e)}")
        
        # Step 3: Initialize Analytics Processor
        try:
            logger.info("🔧 Setting up analytics processor...")
            if self.analytical_store.is_loaded:
                analytics_success = self.analytics_processor.load_data(self.analytical_store.df)
            else:
                analytics_success = False
            
            if analytics_success:
                results["analytics_processor"]["status"] = "success"
                results["analytics_processor"]["info"] = self.analytics_processor.get_dataset_info()
                logger.info("✅ Analytics processor loaded successfully")
            else:
                results["analytics_processor"]["status"] = "failed"
                results["analytics_processor"]["error"] = "Failed to load analytics processor"
                logger.error("❌ Failed to load analytics processor")
                
        except Exception as e:
            results["analytics_processor"]["status"] = "failed"
            results["analytics_processor"]["error"] = str(e)
            logger.error(f"❌ Analytics processor error: {str(e)}")
        
        # Determine overall status
        analytical_ok = results["analytical_store"]["status"] == "success"
        rag_ok = results["rag_processor"]["status"] == "success"
        analytics_ok = results["analytics_processor"]["status"] == "success"
        
        if analytical_ok and rag_ok and analytics_ok:
            results["overall_status"] = "success"
            self.is_initialized = True
            logger.info("🎉 Enhanced data pipeline completed successfully!")
        elif analytical_ok and (rag_ok or analytics_ok):
            results["overall_status"] = "partial"
            self.is_initialized = True
            logger.warning("⚠️ Data pipeline completed with some failures")
        else:
            results["overall_status"] = "failed"
            logger.error("💥 Data pipeline failed completely")
        
        return results
    
    def route_query(self, question: str) -> Tuple[str, str]:
        """
        Enhanced query routing with improved logic.
        
        Args:
            question (str): The user's question
            
        Returns:
            Tuple[str, str]: (query_type, reasoning)
        """
        question_lower = question.lower()
        
        # Strong analytics indicators
        strong_analytics = [
            'total', 'sum', 'average', 'mean', 'count', 'revenue', 'turnover',
            'group by', 'grouped by', 'breakdown', 'segment', 'aggregat',
            'calculate', 'show me the', 'statistics', 'data', 'numbers'
        ]
        
        # Strong semantic indicators
        strong_semantic = [
            'explain', 'how does', 'what is', 'tell me about', 'describe',
            'rule', 'policy', 'guideline', 'procedure', 'process', 'how to',
            'why', 'when', 'where', 'definition', 'meaning'
        ]
        
        # Count indicators
        analytics_score = sum(1 for indicator in strong_analytics if indicator in question_lower)
        semantic_score = sum(1 for indicator in strong_semantic if indicator in question_lower)
        
        # Decision logic
        if analytics_score > semantic_score:
            reasoning = f"Contains {analytics_score} analytics indicators: {[ind for ind in strong_analytics if ind in question_lower][:3]}"
            return "analytics", reasoning
        elif semantic_score > analytics_score:
            reasoning = f"Contains {semantic_score} semantic indicators: {[ind for ind in strong_semantic if ind in question_lower][:3]}"
            return "semantic", reasoning
        else:
            # Tie-breaker: check for specific patterns
            if any(word in question_lower for word in ['by country', 'by segment', 'by category']):
                return "analytics", "Contains grouping/aggregation pattern"
            elif question_lower.startswith(('what', 'how', 'why', 'when', 'where')):
                return "semantic", "Question word pattern suggests information retrieval"
            else:
                return "analytics", "Default to analytics for data-oriented queries"
    
    async def process_query(self, question: str, persona: str = "user") -> Dict[str, Any]:
        """
        Process query through the complete pipeline with specialized mini-brains.
        
        Args:
            question (str): User's question
            persona (str): User's role/persona
            
        Returns:
            Dict: Complete response with results
        """
        logger.info(f"🧠 Processing query: '{question}' (persona: {persona})")
        
        if not self.is_initialized:
            return {
                "error": "System not initialized",
                "message": "Please initialize the data stores first using /init-data endpoint",
                "question": question,
                "persona": persona
            }
        
        # Step 1: Route the query
        query_type, reasoning = self.route_query(question)
        logger.info(f"🎯 Routed to: {query_type} ({reasoning})")
        
        # Step 2: Process with appropriate mini-brain
        try:
            if query_type == "analytics":
                # Use Analytics Processor (Data Analyst)
                result = self.analytics_processor.process_analytics_query(question)
                result["routing_reasoning"] = reasoning
                
            else:  # semantic
                # Use RAG Processor (Librarian) with persona styling
                result = self.rag_processor.process_semantic_query(question, persona)
                result["routing_reasoning"] = reasoning
            
            # Add common metadata
            result.update({
                "question_asked": question,
                "persona_used": persona,
                "detected_query_type": query_type,
                "system_status": "operational"
            })
            
            return result
            
        except Exception as e:
            logger.error(f"❌ Error processing query: {str(e)}")
            return {
                "error": str(e),
                "question_asked": question,
                "persona_used": persona,
                "detected_query_type": query_type,
                "routing_reasoning": reasoning,
                "system_status": "error"
            }
    
    def get_system_status(self) -> Dict[str, Any]:
        """
        Get comprehensive system status.
        
        Returns:
            Dict: System status information
        """
        return {
            "is_initialized": self.is_initialized,
            "analytical_store": {
                "is_loaded": self.analytical_store.is_loaded,
                "info": self.analytical_store.get_data_info() if self.analytical_store.is_loaded else None
            },
            "rag_processor": {
                "is_loaded": self.rag_processor.is_loaded,
                "info": self.rag_processor.get_collection_info() if self.rag_processor.is_loaded else None
            },
            "analytics_processor": {
                "is_loaded": self.analytics_processor.is_loaded,
                "info": self.analytics_processor.get_dataset_info() if self.analytics_processor.is_loaded else None
            },
            "capabilities": {
                "semantic_search": self.rag_processor.is_loaded,
                "analytics_queries": self.analytics_processor.is_loaded,
                "llm_integration": self.rag_processor.llm_model is not None
            }
        }

# Initialize global instance (load API key from environment)
enhanced_data_manager = EnhancedDataManager(
    gemini_api_key=os.getenv('GEMINI_API_KEY')
)
