"""
Vector store management using ChromaDB and FAISS.
"""

import os
from typing import List, Dict, Any, Optional, Tuple
import numpy as np
from pathlib import Path
import json

# ChromaDB
try:
    import chromadb
    from chromadb.config import Settings
    CHROMADB_AVAILABLE = True
except ImportError:
    CHROMADB_AVAILABLE = False

# FAISS
try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False


class ChromaDBStore:
    """Vector store using ChromaDB."""
    
    def __init__(self, persist_directory: str = "vector_store/chromadb"):
        """
        Initialize ChromaDB store.
        
        Args:
            persist_directory: Directory to persist the database
        """
        if not CHROMADB_AVAILABLE:
            raise ImportError("ChromaDB not installed. Install with: pip install chromadb")
        
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        
        self.client = chromadb.PersistentClient(path=str(self.persist_directory))
        self.collection = None
    
    def create_collection(
        self, 
        collection_name: str = "complaints",
        overwrite: bool = False
    ):
        """
        Create or get a collection.
        
        Args:
            collection_name: Name of the collection
            overwrite: Whether to delete existing collection
        """
        if overwrite:
            try:
                self.client.delete_collection(name=collection_name)
            except:
                pass
        
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def add_documents(
        self,
        texts: List[str],
        embeddings: np.ndarray,
        metadatas: List[Dict[str, Any]],
        ids: List[str]
    ):
        """
        Add documents to the collection.
        
        Args:
            texts: List of text chunks
            embeddings: Numpy array of embeddings
            metadatas: List of metadata dictionaries
            ids: List of unique IDs
        """
        if self.collection is None:
            raise ValueError("Collection not created. Call create_collection first.")
        
        # Convert embeddings to list
        embeddings_list = embeddings.tolist()
        
        # Add in batches to avoid memory issues
        batch_size = 1000
        for i in range(0, len(texts), batch_size):
            batch_texts = texts[i:i + batch_size]
            batch_embeddings = embeddings_list[i:i + batch_size]
            batch_metadatas = metadatas[i:i + batch_size]
            batch_ids = ids[i:i + batch_size]
            
            self.collection.add(
                documents=batch_texts,
                embeddings=batch_embeddings,
                metadatas=batch_metadatas,
                ids=batch_ids
            )
            
            print(f"Added batch {i // batch_size + 1}: {len(batch_texts)} documents")
    
    def query(
        self,
        query_embedding: np.ndarray,
        top_k: int = 5,
        filter_dict: Optional[Dict[str, Any]] = None
    ) -> Tuple[List[str], List[Dict[str, Any]], List[float]]:
        """
        Query the vector store.
        
        Args:
            query_embedding: Query embedding vector
            top_k: Number of results to return
            filter_dict: Optional metadata filter
            
        Returns:
            Tuple of (texts, metadatas, distances)
        """
        if self.collection is None:
            raise ValueError("Collection not created. Call create_collection first.")
        
        # Query
        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k,
            where=filter_dict
        )
        
        texts = results['documents'][0]
        metadatas = results['metadatas'][0]
        distances = results['distances'][0]
        
        return texts, metadatas, distances


class FAISSStore:
    """Vector store using FAISS."""
    
    def __init__(self, embedding_dim: int = 384):
        """
        Initialize FAISS store.
        
        Args:
            embedding_dim: Dimension of embeddings
        """
        if not FAISS_AVAILABLE:
            raise ImportError("FAISS not installed. Install with: pip install faiss-cpu")
        
        self.embedding_dim = embedding_dim
        self.index = None
        self.texts = []
        self.metadatas = []
    
    def create_index(self, use_gpu: bool = False):
        """
        Create FAISS index.
        
        Args:
            use_gpu: Whether to use GPU (requires faiss-gpu)
        """
        # Create index with cosine similarity (L2 normalized)
        self.index = faiss.IndexFlatIP(self.embedding_dim)
        
        if use_gpu and faiss.get_num_gpus() > 0:
            res = faiss.StandardGpuResources()
            self.index = faiss.index_cpu_to_gpu(res, 0, self.index)
    
    def add_documents(
        self,
        texts: List[str],
        embeddings: np.ndarray,
        metadatas: List[Dict[str, Any]]
    ):
        """
        Add documents to the index.
        
        Args:
            texts: List of text chunks
            embeddings: Numpy array of embeddings
            metadatas: List of metadata dictionaries
        """
        if self.index is None:
            raise ValueError("Index not created. Call create_index first.")
        
        # Normalize embeddings for cosine similarity
        embeddings = embeddings.astype('float32')
        faiss.normalize_L2(embeddings)
        
        # Add to index
        self.index.add(embeddings)
        
        # Store texts and metadata
        self.texts.extend(texts)
        self.metadatas.extend(metadatas)
        
        print(f"Added {len(texts)} documents. Total: {len(self.texts)}")
    
    def query(
        self,
        query_embedding: np.ndarray,
        top_k: int = 5
    ) -> Tuple[List[str], List[Dict[str, Any]], List[float]]:
        """
        Query the index.
        
        Args:
            query_embedding: Query embedding vector
            top_k: Number of results to return
            
        Returns:
            Tuple of (texts, metadatas, scores)
        """
        if self.index is None:
            raise ValueError("Index not created. Call create_index first.")
        
        # Normalize query
        query_embedding = query_embedding.reshape(1, -1).astype('float32')
        faiss.normalize_L2(query_embedding)
        
        # Search
        scores, indices = self.index.search(query_embedding, top_k)
        
        # Get results
        results_texts = [self.texts[idx] for idx in indices[0]]
        results_metadatas = [self.metadatas[idx] for idx in indices[0]]
        results_scores = scores[0].tolist()
        
        return results_texts, results_metadatas, results_scores
    
    def save(self, directory: str):
        """
        Save index and metadata to disk.
        
        Args:
            directory: Directory to save to
        """
        directory = Path(directory)
        directory.mkdir(parents=True, exist_ok=True)
        
        # Save FAISS index
        if faiss.get_num_gpus() > 0:
            # Move to CPU before saving
            index_cpu = faiss.index_gpu_to_cpu(self.index)
            faiss.write_index(index_cpu, str(directory / "index.faiss"))
        else:
            faiss.write_index(self.index, str(directory / "index.faiss"))
        
        # Save texts and metadata
        with open(directory / "texts.json", 'w', encoding='utf-8') as f:
            json.dump(self.texts, f)
        
        with open(directory / "metadatas.json", 'w', encoding='utf-8') as f:
            json.dump(self.metadatas, f)
        
        print(f"Saved index to {directory}")
    
    def load(self, directory: str, use_gpu: bool = False):
        """
        Load index and metadata from disk.
        
        Args:
            directory: Directory to load from
            use_gpu: Whether to use GPU
        """
        directory = Path(directory)
        
        # Load FAISS index
        self.index = faiss.read_index(str(directory / "index.faiss"))
        
        if use_gpu and faiss.get_num_gpus() > 0:
            res = faiss.StandardGpuResources()
            self.index = faiss.index_cpu_to_gpu(res, 0, self.index)
        
        # Load texts and metadata
        with open(directory / "texts.json", 'r', encoding='utf-8') as f:
            self.texts = json.load(f)
        
        with open(directory / "metadatas.json", 'r', encoding='utf-8') as f:
            self.metadatas = json.load(f)
        
        print(f"Loaded index from {directory}")
        print(f"Total documents: {len(self.texts)}")
