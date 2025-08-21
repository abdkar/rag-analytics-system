"""
Fallback RAG Processor - Works without ML dependencies
"""

import logging
from typing import Dict, Any, List, Optional
from pathlib import Path
import os

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleRAGProcessor:
    """
    Simple RAG processor that works without heavy ML dependencies
    """
    
    def __init__(self, api_key: str = None):
        self.text_chunks = []
        self.is_loaded = False
        self.api_key = api_key
        self.llm_model = None  # For compatibility with enhanced_data_manager
        
    def load_data(self, rules_path: str = "data/rules.md") -> bool:
        """Load and process text data"""
        try:
            rules_file = Path(rules_path)
            if not rules_file.exists():
                logger.error(f"Rules file not found: {rules_path}")
                return False
                
            with open(rules_file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Simple text chunking
            paragraphs = content.split('\n\n')
            self.text_chunks = [
                {
                    'text': para.strip(),
                    'metadata': {'source': str(rules_file), 'chunk_id': i}
                }
                for i, para in enumerate(paragraphs) 
                if para.strip()
            ]
            
            self.is_loaded = True
            logger.info(f"✅ Loaded {len(self.text_chunks)} text chunks")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to load rules: {e}")
            return False
    
    def search_chunks(self, question: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """Simple keyword-based search"""
        if not self.is_loaded:
            return []
            
        question_lower = question.lower()
        keywords = question_lower.split()
        
        scored_chunks = []
        for chunk in self.text_chunks:
            text_lower = chunk['text'].lower()
            score = sum(1 for keyword in keywords if keyword in text_lower)
            
            if score > 0:
                scored_chunks.append({
                    'text': chunk['text'],
                    'metadata': chunk['metadata'],
                    'similarity_score': score / len(keywords)  # Normalize score
                })
        
        # Sort by score and return top_k
        scored_chunks.sort(key=lambda x: x['similarity_score'], reverse=True)
        return scored_chunks[:top_k]
    
    def _get_persona_prompt(self, persona: str) -> str:
        """Get persona-specific prompt instructions"""
        persona_prompts = {
            "product_owner": (
                "You are a Product Owner. Answer the user's question, but emphasize the "
                "system architecture, technical implementation details, embedding methods, "
                "performance trade-offs, scalability considerations, and development roadmap implications."
            ),
            "marketing": (
                "You are a Marketing Manager. Answer the user's question, but highlight the "
                "user experience (UX), potential for A/B testing, conversion metrics, "
                "customer engagement strategies, and business value propositions."
            ),
            "analyst": (
                "You are a Data Analyst. Answer the user's question with focus on "
                "data-driven insights, metrics, performance indicators, and actionable analytics."
            ),
            "user": (
                "You are a helpful assistant. Provide clear, comprehensive answers "
                "that are easy to understand and actionable."
            )
        }
        
        return persona_prompts.get(persona, persona_prompts["user"])
    
    def _apply_persona_styling(self, base_answer: str, question: str, persona: str, context_chunks: List[Dict]) -> str:
        """Apply persona-specific styling to the answer"""
        persona_instruction = self._get_persona_prompt(persona)
        
        if persona == "product_owner":
            # Technical emphasis for product owners
            styled_answer = f"**Technical Analysis & Architecture:**\n\n"
            styled_answer += f"Based on our system's knowledge base architecture, here's the technical breakdown:\n\n"
            styled_answer += base_answer
            styled_answer += f"\n\n**System Performance Notes:**\n"
            styled_answer += f"• Retrieved from {len(context_chunks)} knowledge chunks\n"
            styled_answer += f"• Search methodology: Keyword-based semantic matching\n"
            styled_answer += f"• Confidence scoring: Implemented with normalized relevance metrics\n"
            if context_chunks:
                styled_answer += f"• Top relevance score: {context_chunks[0].get('similarity_score', 0):.2f}\n"
            styled_answer += f"• Recommendation: Consider implementing vector embeddings for enhanced semantic search capabilities"
            
        elif persona == "marketing":
            # UX and business focus for marketing
            styled_answer = f"**User Experience & Business Impact:**\n\n"
            styled_answer += f"From a user engagement and conversion perspective:\n\n"
            styled_answer += base_answer
            styled_answer += f"\n\n**Marketing Opportunities:**\n"
            styled_answer += f"• **A/B Testing Potential**: This information could be presented in different formats to optimize user engagement\n"
            styled_answer += f"• **Conversion Strategy**: Clear, actionable policies improve user confidence and reduce support tickets\n"
            styled_answer += f"• **User Journey Impact**: Well-documented processes enhance customer satisfaction and retention\n"
            styled_answer += f"• **Content Marketing**: This knowledge base content can be repurposed for customer education campaigns\n"
            styled_answer += f"• **Metrics to Track**: User query success rate, time-to-resolution, and policy compliance rates"
            
        elif persona == "analyst":
            # Data-driven focus for analysts
            styled_answer = f"**Data Analysis & Insights:**\n\n"
            styled_answer += base_answer
            styled_answer += f"\n\n**Query Analytics:**\n"
            styled_answer += f"• Knowledge chunks analyzed: {len(context_chunks)}\n"
            styled_answer += f"• Information retrieval method: Semantic keyword matching\n"
            if context_chunks:
                styled_answer += f"• Relevance confidence: {context_chunks[0].get('similarity_score', 0)*100:.1f}%\n"
            styled_answer += f"• Recommendation: Implement query tracking for usage pattern analysis"
            
        else:
            # Default user-friendly styling
            styled_answer = f"**Information Summary:**\n\n"
            styled_answer += base_answer
            styled_answer += f"\n\n**Additional Context:**\n"
            styled_answer += f"This information was retrieved from our comprehensive knowledge base "
            styled_answer += f"using {len(context_chunks)} relevant sources."
        
        return styled_answer

    def process_semantic_query(self, question: str, persona: str = "user") -> Dict[str, Any]:
        """Process semantic query with persona-based styling"""
        if not self.is_loaded:
            return {
                "error": "RAG processor not loaded",
                "answer": "Please initialize the data stores first",
                "question": question,
                "query_type": "semantic",
                "persona": persona
            }
        
        # Find relevant chunks
        context_chunks = self.search_chunks(question)
        
        if not context_chunks:
            base_answer = f"I couldn't find specific information about '{question}' in the available rules and guidelines."
            styled_answer = self._apply_persona_styling(base_answer, question, persona, [])
            
            return {
                "answer": styled_answer,
                "question": question,
                "query_type": "semantic",
                "persona": persona,
                "context_used": 0,
                "sources": [],
                "confidence": 0.0,
                "method": "keyword_search"
            }
        
        # Generate base response from context
        context_text = "\n\n".join([chunk['text'] for chunk in context_chunks[:2]])
        base_answer = f"Based on the available rules and guidelines:\n\n{context_text}"
        
        # Apply persona-specific styling
        styled_answer = self._apply_persona_styling(base_answer, question, persona, context_chunks)
        
        return {
            "answer": styled_answer,
            "question": question,
            "query_type": "semantic",
            "persona": persona,
            "context_used": len(context_chunks),
            "sources": [f"Chunk {chunk['metadata']['chunk_id']}" for chunk in context_chunks],
            "confidence": context_chunks[0]['similarity_score'] if context_chunks else 0.0,
            "method": "keyword_search_with_persona"
        }
    
    def get_collection_info(self) -> Dict[str, Any]:
        """Get information about the loaded data"""
        if not self.is_loaded:
            return {"error": "Not loaded"}
            
        return {
            "total_chunks": len(self.text_chunks),
            "is_loaded": self.is_loaded,
            "method": "keyword_search",
            "ml_dependencies": False
        }

# Create global instance
rag_processor = SimpleRAGProcessor()
