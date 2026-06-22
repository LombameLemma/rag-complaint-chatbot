"""
Retrieval module for semantic search over complaint embeddings.
"""

from typing import List, Dict, Any, Tuple, Optional
import numpy as np
from src.embeddings import EmbeddingGenerator
from src.vector_store import ChromaDBStore, FAISSStore


class ComplaintRetriever:
    """Retrieves relevant complaint chunks based on semantic similarity."""
    
    def __init__(
        self,
        vector_store_type: str = "chromadb",
        vector_store_path: str = "vector_store/",
        embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    ):
        """
        Initialize retriever.
        
        Args:
            vector_store_type: Type of vector store ('chromadb' or 'faiss')
            vector_store_path: Path to persisted vector store
            embedding_model: Name of embedding model
        """
        self.vector_store_type = vector_store_type.lower()
        self.vector_store_path = vector_store_path
        
        # Initialize embedding generator
        print("Initializing embedding model...")
        self.embedder = EmbeddingGenerator(embedding_model)
        
        # Initialize vector store
        print(f"Loading {vector_store_type} vector store...")
        if self.vector_store_type == "chromadb":
            self.vector_store = ChromaDBStore(vector_store_path)
            self.vector_store.create_collection("complaints")
        elif self.vector_store_type == "faiss":
            self.vector_store = FAISSStore(
                embedding_dim=self.embedder.get_embedding_dimension()
            )
            self.vector_store.load(vector_store_path)
        else:
            raise ValueError(f"Unsupported vector store type: {vector_store_type}")
        
        print("Retriever initialized successfully")
    
    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        filter_product: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve most relevant complaint chunks for a query.
        
        Args:
            query: User's question
            top_k: Number of results to return
            filter_product: Optional product filter
            
        Returns:
            List of dictionaries with 'text', 'metadata', and 'score'
        """
        # Generate query embedding
        query_embedding = self.embedder.encode_query(query)
        
        # Query vector store
        if self.vector_store_type == "chromadb":
            filter_dict = {"product_category": filter_product} if filter_product else None
            texts, metadatas, scores = self.vector_store.query(
                query_embedding,
                top_k=top_k,
                filter_dict=filter_dict
            )
        else:  # faiss
            texts, metadatas, scores = self.vector_store.query(
                query_embedding,
                top_k=top_k
            )
            
            # Apply product filter if specified
            if filter_product:
                filtered_results = []
                for text, metadata, score in zip(texts, metadatas, scores):
                    if metadata.get('product_category') == filter_product:
                        filtered_results.append((text, metadata, score))
                
                if filtered_results:
                    texts, metadatas, scores = zip(*filtered_results)
                else:
                    texts, metadatas, scores = [], [], []
        
        # Format results
        results = []
        for text, metadata, score in zip(texts, metadatas, scores):
            results.append({
                'text': text,
                'metadata': metadata,
                'score': score
            })
        
        return results
