"""
Vector Store for Unstructured Data (rules.md)

This module handles loading, processing, and querying unstructured text data
using embeddings and vector similarity search via ChromaDB.
"""

import os
import hashlib
from pathlib import Path
from typing import List, Dict, Any, Optional
import logging

# Vector store and embeddings
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

# Text processing
import markdown
import re

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VectorStore:
    """
    Handles unstructured text data storage and semantic search for rules.md
    Uses ChromaDB for vector storage and SentenceTransformers for embeddings.
    """
    
    def __init__(self, md_path: str = None, collection_name: str = "business_rules"):
        """
        Initialize the vector store.
        
        Args:
            md_path (str): Path to the rules.md file
            collection_name (str): Name for the ChromaDB collection
        """
        self.md_path = md_path or "data/rules.md"
        self.collection_name = collection_name
        self.client = None
        self.collection = None
        self.embedding_model = None
        self.is_loaded = False
        self.chunks = []
        
    def initialize_components(self) -> bool:
        """
        Initialize ChromaDB client and embedding model.
        
        Returns:
            bool: True if initialization successful
        """
        try:
            # Initialize ChromaDB client with persistent storage
            db_path = Path(__file__).parent.parent.parent / "vector_db"
            db_path.mkdir(exist_ok=True)
            
            self.client = chromadb.PersistentClient(
                path=str(db_path),
                settings=Settings(
                    anonymized_telemetry=False,
                    allow_reset=True
                )
            )
            
            # Initialize embedding model
            logger.info("Loading SentenceTransformer model...")
            self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
            
            # Get or create collection
            try:
                self.collection = self.client.get_collection(name=self.collection_name)
                logger.info(f"Using existing collection: {self.collection_name}")
            except:
                self.collection = self.client.create_collection(
                    name=self.collection_name,
                    metadata={"description": "Business rules and guidelines"}
                )
                logger.info(f"Created new collection: {self.collection_name}")
            
            return True
            
        except Exception as e:
            logger.error(f"Error initializing components: {str(e)}")
            return False
    
    def load_and_process_markdown(self) -> List[Dict[str, Any]]:
        """
        Load and process the markdown file into chunks.
        
        Returns:
            List[Dict]: List of processed text chunks with metadata
        """
        try:
            # Convert relative path to absolute
            md_file = Path(self.md_path)
            if not md_file.is_absolute():
                md_file = Path(__file__).parent.parent.parent / md_file
            
            logger.info(f"Loading markdown from: {md_file}")
            
            with open(md_file, 'r', encoding='utf-8') as file:
                content = file.read()
            
            # Convert markdown to plain text (removing markdown formatting)
            html = markdown.markdown(content)
            plain_text = re.sub('<[^<]+?>', '', html)
            
            # Split into meaningful chunks
            chunks = self._split_into_chunks(plain_text, content)
            
            logger.info(f"Created {len(chunks)} text chunks")
            return chunks
            
        except FileNotFoundError:
            logger.error(f"Markdown file not found: {md_file}")
            return []
        except Exception as e:
            logger.error(f"Error processing markdown: {str(e)}")
            return []
    
    def _split_into_chunks(self, plain_text: str, original_content: str) -> List[Dict[str, Any]]:
        """
        Split text into meaningful chunks based on sections and paragraphs.
        
        Args:
            plain_text (str): Plain text content
            original_content (str): Original markdown content
            
        Returns:
            List[Dict]: Text chunks with metadata
        """
        chunks = []
        
        # Split by markdown headers first
        sections = re.split(r'\n(?=#)', original_content)
        
        for i, section in enumerate(sections):
            if section.strip():
                # Extract header if present
                header_match = re.match(r'#+\s*(.+)', section)
                header = header_match.group(1) if header_match else f"Section {i+1}"
                
                # Convert to plain text
                section_html = markdown.markdown(section)
                section_text = re.sub('<[^<]+?>', '', section_html).strip()
                
                if len(section_text) > 50:  # Only include substantial chunks
                    # Further split long sections into paragraphs
                    paragraphs = [p.strip() for p in section_text.split('\n\n') if p.strip()]
                    
                    if len(paragraphs) == 1 and len(section_text) < 1000:
                        # Small section, keep as one chunk
                        chunks.append({
                            'text': section_text,
                            'header': header,
                            'chunk_id': f"chunk_{len(chunks)+1}",
                            'chunk_type': 'section',
                            'word_count': len(section_text.split())
                        })
                    else:
                        # Large section, split into paragraphs
                        for j, paragraph in enumerate(paragraphs):
                            if len(paragraph) > 30:  # Only substantial paragraphs
                                chunks.append({
                                    'text': paragraph,
                                    'header': header,
                                    'chunk_id': f"chunk_{len(chunks)+1}",
                                    'chunk_type': 'paragraph',
                                    'paragraph_index': j,
                                    'word_count': len(paragraph.split())
                                })
        
        return chunks
    
    def create_embeddings(self, chunks: List[Dict[str, Any]]) -> List[List[float]]:
        """
        Create embeddings for text chunks.
        
        Args:
            chunks (List[Dict]): Text chunks to embed
            
        Returns:
            List[List[float]]: Embeddings for each chunk
        """
        try:
            texts = [chunk['text'] for chunk in chunks]
            logger.info(f"Creating embeddings for {len(texts)} text chunks...")
            
            embeddings = self.embedding_model.encode(
                texts,
                show_progress_bar=True,
                convert_to_numpy=True
            )
            
            return embeddings.tolist()
            
        except Exception as e:
            logger.error(f"Error creating embeddings: {str(e)}")
            return []
    
    def store_embeddings(self, chunks: List[Dict[str, Any]], 
                        embeddings: List[List[float]]) -> bool:
        """
        Store chunks and embeddings in ChromaDB.
        
        Args:
            chunks (List[Dict]): Text chunks with metadata
            embeddings (List[List[float]]): Corresponding embeddings
            
        Returns:
            bool: True if storage successful
        """
        try:
            # Prepare data for ChromaDB
            ids = [chunk['chunk_id'] for chunk in chunks]
            documents = [chunk['text'] for chunk in chunks]
            metadatas = []
            
            for chunk in chunks:
                metadata = {k: v for k, v in chunk.items() if k != 'text'}
                metadatas.append(metadata)
            
            # Clear existing data (for fresh loading)
            try:
                self.collection.delete()
                logger.info("Cleared existing collection data")
            except:
                pass
            
            # Add documents with embeddings
            self.collection.add(
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas,
                ids=ids
            )
            
            logger.info(f"Stored {len(chunks)} chunks in vector database")
            return True
            
        except Exception as e:
            logger.error(f"Error storing embeddings: {str(e)}")
            return False
    
    def load_data(self) -> bool:
        """
        Complete data loading pipeline: initialize, process, embed, and store.
        
        Returns:
            bool: True if data loaded successfully
        """
        try:
            # Initialize components
            if not self.initialize_components():
                return False
            
            # Load and process markdown
            chunks = self.load_and_process_markdown()
            if not chunks:
                return False
            
            # Create embeddings
            embeddings = self.create_embeddings(chunks)
            if not embeddings:
                return False
            
            # Store in vector database
            if not self.store_embeddings(chunks, embeddings):
                return False
            
            self.chunks = chunks
            self.is_loaded = True
            
            logger.info("Vector store loaded successfully!")
            return True
            
        except Exception as e:
            logger.error(f"Error in data loading pipeline: {str(e)}")
            return False
    
    def semantic_search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Perform semantic search for similar content.
        
        Args:
            query (str): Search query
            top_k (int): Number of top results to return
            
        Returns:
            List[Dict]: Search results with similarity scores
        """
        if not self.is_loaded:
            return []
        
        try:
            # Create query embedding
            query_embedding = self.embedding_model.encode([query]).tolist()[0]
            
            # Search in ChromaDB
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k,
                include=['documents', 'metadatas', 'distances']
            )
            
            # Format results
            formatted_results = []
            for i in range(len(results['documents'][0])):
                result = {
                    'text': results['documents'][0][i],
                    'metadata': results['metadatas'][0][i],
                    'similarity_score': 1 - results['distances'][0][i],  # Convert distance to similarity
                    'rank': i + 1
                }
                formatted_results.append(result)
            
            return formatted_results
            
        except Exception as e:
            logger.error(f"Error in semantic search: {str(e)}")
            return []
    
    def detect_semantic_keywords(self, query: str) -> bool:
        """
        Detect if a query contains semantic/rule-based keywords.
        
        Args:
            query (str): The query string to analyze
            
        Returns:
            bool: True if semantic keywords found
        """
        semantic_keywords = [
            'rule', 'policy', 'guideline', 'procedure',
            'how to', 'what is', 'explain', 'describe',
            'classification', 'category', 'business rule',
            'process', 'workflow', 'standard', 'requirement'
        ]
        
        query_lower = query.lower()
        return any(keyword in query_lower for keyword in semantic_keywords)
    
    def get_collection_info(self) -> Dict[str, Any]:
        """
        Get information about the vector collection.
        
        Returns:
            Dict: Collection statistics and information
        """
        if not self.is_loaded:
            return {"error": "Vector store not loaded"}
        
        try:
            count = self.collection.count()
            
            return {
                "collection_name": self.collection_name,
                "total_chunks": count,
                "embedding_model": "all-MiniLM-L6-v2",
                "embedding_dimension": 384,
                "chunks_loaded": len(self.chunks),
                "average_chunk_length": sum(chunk['word_count'] for chunk in self.chunks) / len(self.chunks) if self.chunks else 0
            }
            
        except Exception as e:
            logger.error(f"Error getting collection info: {str(e)}")
            return {"error": str(e)}

# Initialize global instance
vector_store = VectorStore()
