"""
Embedding generation utilities using sentence transformers.
"""

from typing import List, Union
import numpy as np
from sentence_transformers import SentenceTransformer
import torch


class EmbeddingGenerator:
    """Generates embeddings for text using sentence transformers."""
    
    def __init__(
        self, 
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
        device: str = None
    ):
        """
        Initialize embedding generator.
        
        Args:
            model_name: Name of the sentence transformer model
            device: Device to run on ('cuda', 'cpu', or None for auto)
        """
        self.model_name = model_name
        
        # Auto-detect device if not specified
        if device is None:
            device = "cuda" if torch.cuda.is_available() else "cpu"
        self.device = device
        
        print(f"Loading embedding model: {model_name}")
        print(f"Using device: {self.device}")
        
        self.model = SentenceTransformer(model_name, device=self.device)
        self.embedding_dim = self.model.get_sentence_embedding_dimension()
        
        print(f"Model loaded. Embedding dimension: {self.embedding_dim}")
    
    def encode(
        self, 
        texts: Union[str, List[str]], 
        batch_size: int = 32,
        show_progress: bool = True
    ) -> np.ndarray:
        """
        Generate embeddings for text(s).
        
        Args:
            texts: Single text string or list of texts
            batch_size: Batch size for encoding
            show_progress: Whether to show progress bar
            
        Returns:
            Numpy array of embeddings
        """
        # Handle single text
        if isinstance(texts, str):
            texts = [texts]
        
        # Generate embeddings
        embeddings = self.model.encode(
            texts,
            batch_size=batch_size,
            show_progress_bar=show_progress,
            convert_to_numpy=True
        )
        
        return embeddings
    
    def encode_query(self, query: str) -> np.ndarray:
        """
        Encode a single query for retrieval.
        
        Args:
            query: Query text
            
        Returns:
            Numpy array embedding
        """
        return self.encode(query, show_progress=False)[0]
    
    def get_embedding_dimension(self) -> int:
        """
        Get the dimension of embeddings produced by this model.
        
        Returns:
            Embedding dimension
        """
        return self.embedding_dim
    
    def save_model(self, path: str):
        """
        Save the model to disk.
        
        Args:
            path: Directory to save model
        """
        self.model.save(path)
        print(f"Model saved to {path}")
    
    @classmethod
    def load_model(cls, path: str, device: str = None):
        """
        Load a saved model from disk.
        
        Args:
            path: Directory containing saved model
            device: Device to load model on
            
        Returns:
            EmbeddingGenerator instance
        """
        instance = cls.__new__(cls)
        instance.model_name = path
        
        if device is None:
            device = "cuda" if torch.cuda.is_available() else "cpu"
        instance.device = device
        
        print(f"Loading model from: {path}")
        instance.model = SentenceTransformer(path, device=device)
        instance.embedding_dim = instance.model.get_sentence_embedding_dimension()
        
        return instance


def compute_similarity(embedding1: np.ndarray, embedding2: np.ndarray) -> float:
    """
    Compute cosine similarity between two embeddings.
    
    Args:
        embedding1: First embedding vector
        embedding2: Second embedding vector
        
    Returns:
        Cosine similarity score
    """
    # Normalize vectors
    norm1 = np.linalg.norm(embedding1)
    norm2 = np.linalg.norm(embedding2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    # Compute cosine similarity
    similarity = np.dot(embedding1, embedding2) / (norm1 * norm2)
    
    return float(similarity)
