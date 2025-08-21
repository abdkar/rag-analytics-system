"""
RAG (Semantic) Query Processor - The Librarian 📚

This module handles semantic/RAG queries by:
1. Converting questions to embeddings
2. Finding relevant context from rules.md
3. Using context to generate natural language answers via LLM
"""

import logging
from typing import Dict, Any, List, Optional
from pathlib import Path
import os
import markdown
import re

# Try to import ML dependencies, use fallbacks if they fail
try:
    from sentence_transformers import SentenceTransformer
    import chromadb
    import google.generativeai as genai
    ML_DEPENDENCIES_AVAILABLE = True
except ImportError as e:
    ML_DEPENDENCIES_AVAILABLE = False
    SentenceTransformer = None
    chromadb = None
    genai = None

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RAGProcessor:
    """
    The Librarian: Handles semantic queries using RAG (Retrieval Augmented Generation)
    """
    
    def __init__(self, api_key: str = None):
        """
        Initialize the RAG processor.
        
        Args:
            api_key (str): Google Gemini API key
        """
        self.embedding_model = None
        self.chroma_client = None
        self.collection = None
        self.is_loaded = False
        self.chunks = []
        
        # Initialize Gemini API
        if api_key:
            genai.configure(api_key=api_key)
            self.llm_model = genai.GenerativeModel('gemini-pro')
        else:
            logger.warning("No Gemini API key provided - using mock responses")
            self.llm_model = None
    
    def load_data(self, rules_path: str = "data/rules.md") -> bool:
        """
        Load and process the rules.md file into a vector store.
        
        Args:
            rules_path (str): Path to the rules markdown file
            
        Returns:
            bool: True if successful
        """
        try:
            # Initialize embedding model
            logger.info("Loading sentence transformer model...")
            self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
            
            # Initialize ChromaDB
            self.chroma_client = chromadb.Client()
            
            # Create or get collection
            try:
                self.collection = self.chroma_client.create_collection(
                    name="business_rules",
                    metadata={"description": "Business rules and guidelines"}
                )
            except:
                # Collection might already exist
                self.collection = self.chroma_client.get_collection("business_rules")
                self.collection.delete()  # Clear existing data
                self.collection = self.chroma_client.create_collection(
                    name="business_rules",
                    metadata={"description": "Business rules and guidelines"}
                )
            
            # Load and process markdown file
            rules_file = Path(rules_path)
            if not rules_file.is_absolute():
                rules_file = Path(__file__).parent.parent.parent / rules_file
                
            logger.info(f"Loading rules from: {rules_file}")
            
            with open(rules_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Process markdown into chunks
            self.chunks = self._chunk_markdown(content)
            
            # Generate embeddings and store in ChromaDB
            if self.chunks:
                texts = [chunk['text'] for chunk in self.chunks]
                embeddings = self.embedding_model.encode(texts).tolist()
                
                # Store in ChromaDB
                self.collection.add(
                    embeddings=embeddings,
                    documents=texts,
                    metadatas=[chunk['metadata'] for chunk in self.chunks],
                    ids=[f"chunk_{i}" for i in range(len(self.chunks))]
                )
                
                logger.info(f"Successfully loaded {len(self.chunks)} text chunks")
                self.is_loaded = True
                return True
            else:
                logger.error("No chunks extracted from markdown file")
                return False
                
        except Exception as e:
            logger.error(f"Error loading RAG data: {str(e)}")
            return False
    
    def _chunk_markdown(self, content: str) -> List[Dict[str, Any]]:
        """
        Break markdown content into meaningful chunks.
        
        Args:
            content (str): Markdown content
            
        Returns:
            List[Dict]: List of chunks with text and metadata
        """
        chunks = []
        
        # Split by main headers
        sections = re.split(r'\n(?=# )', content)
        
        for section in sections:
            if not section.strip():
                continue
                
            # Extract main header
            lines = section.split('\n')
            main_header = lines[0].strip('#').strip() if lines else "Unknown Section"
            
            # Split by sub-headers within this section
            subsections = re.split(r'\n(?=## )', section)
            
            for subsection in subsections:
                if not subsection.strip():
                    continue
                    
                # Extract sub-header if exists
                sub_lines = subsection.split('\n')
                sub_header = None
                for line in sub_lines:
                    if line.startswith('##'):
                        sub_header = line.strip('#').strip()
                        break
                
                # Clean up the text
                text = subsection.strip()
                if len(text) > 50:  # Only include substantial chunks
                    chunks.append({
                        'text': text,
                        'metadata': {
                            'section': main_header,
                            'subsection': sub_header or main_header,
                            'length': len(text.split())
                        }
                    })
        
        return chunks
    
    def semantic_search(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Perform semantic search to find relevant context.
        
        Args:
            query (str): The user's question
            top_k (int): Number of top results to return
            
        Returns:
            List[Dict]: Relevant text chunks with similarity scores
        """
        if not self.is_loaded:
            logger.error("RAG processor not loaded")
            return []
        
        try:
            # Generate query embedding
            query_embedding = self.embedding_model.encode([query]).tolist()[0]
            
            # Search ChromaDB
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k
            )
            
            # Format results
            formatted_results = []
            if results['documents']:
                for i, (doc, metadata, distance) in enumerate(zip(
                    results['documents'][0],
                    results['metadatas'][0], 
                    results['distances'][0]
                )):
                    formatted_results.append({
                        'text': doc,
                        'metadata': metadata,
                        'similarity_score': 1 - distance,  # Convert distance to similarity
                        'rank': i + 1
                    })
            
            return formatted_results
            
        except Exception as e:
            logger.error(f"Error in semantic search: {str(e)}")
            return []
    
    def generate_rag_answer(self, question: str, context_chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate answer using RAG (Retrieval Augmented Generation).
        
        Args:
            question (str): User's question
            context_chunks (List[Dict]): Retrieved relevant context
            
        Returns:
            Dict: Generated answer with metadata
        """
        try:
            # Combine context chunks
            combined_context = "\n\n".join([
                f"**{chunk['metadata'].get('subsection', 'Section')}:**\n{chunk['text']}"
                for chunk in context_chunks
            ])
            
            # Build RAG prompt
            rag_prompt = f"""Based only on the following business rules and guidelines, answer the user's question. 
If the information is not available in the provided context, say so clearly.

CONTEXT:
{combined_context}

QUESTION: {question}

Please provide a direct, factual answer based only on the provided context."""

            # Generate response
            if self.llm_model:
                response = self.llm_model.generate_content(rag_prompt)
                answer = response.text
            else:
                # Mock response for testing
                answer = f"Based on the business rules, here's what I found regarding '{question}'. The relevant section mentions: {context_chunks[0]['text'][:200]}..." if context_chunks else "I couldn't find relevant information in the business rules."
            
            return {
                "answer": answer,
                "context_used": len(context_chunks),
                "sources": [chunk['metadata'].get('subsection', 'Unknown') for chunk in context_chunks],
                "confidence": context_chunks[0]['similarity_score'] if context_chunks else 0.0,
                "method": "RAG (Retrieval Augmented Generation)"
            }
            
        except Exception as e:
            logger.error(f"Error generating RAG answer: {str(e)}")
            return {
                "answer": f"I encountered an error while processing your question: {str(e)}",
                "context_used": 0,
                "sources": [],
                "confidence": 0.0,
                "method": "Error"
            }
    
    def process_semantic_query(self, question: str) -> Dict[str, Any]:
        """
        Complete semantic query processing pipeline.
        
        Args:
            question (str): User's semantic question
            
        Returns:
            Dict: Complete response with answer and metadata
        """
        logger.info(f"Processing semantic query: {question}")
        
        if not self.is_loaded:
            return {
                "error": "RAG system not loaded",
                "answer": "The knowledge base is not available. Please initialize the system first.",
                "method": "Error"
            }
        
        # Step 1: Retrieve relevant context
        context_chunks = self.semantic_search(question, top_k=3)
        
        if not context_chunks:
            return {
                "answer": "I couldn't find relevant information in the business rules to answer your question.",
                "context_used": 0,
                "sources": [],
                "confidence": 0.0,
                "method": "RAG (No relevant context found)"
            }
        
        # Step 2: Generate answer using RAG
        result = self.generate_rag_answer(question, context_chunks)
        
        # Add query metadata
        result.update({
            "question": question,
            "query_type": "semantic",
            "processing_method": "RAG (Retrieval Augmented Generation)"
        })
        
        return result
    
    def get_collection_info(self) -> Dict[str, Any]:
        """Get information about the loaded collection."""
        if not self.is_loaded:
            return {"error": "Not loaded"}
        
        return {
            "total_chunks": len(self.chunks),
            "embedding_model": "all-MiniLM-L6-v2",
            "vector_store": "ChromaDB",
            "is_loaded": self.is_loaded,
            "average_chunk_length": sum(chunk['metadata']['length'] for chunk in self.chunks) / len(self.chunks) if self.chunks else 0
        }

# Initialize global instance
rag_processor = RAGProcessor()
