"""
Complete RAG pipeline combining retrieval and generation.
"""

from typing import List, Dict, Any, Tuple
from src.retriever import ComplaintRetriever
from src.generator import AnswerGenerator


class RAGPipeline:
    """End-to-end RAG pipeline for complaint analysis."""
    
    def __init__(
        self,
        vector_store_type: str = "chromadb",
        vector_store_path: str = "vector_store/",
        embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2",
        llm_model: str = "gpt2"
    ):
        """
        Initialize RAG pipeline.
        
        Args:
            vector_store_type: Type of vector store
            vector_store_path: Path to vector store
            embedding_model: Embedding model name
            llm_model: LLM model name
        """
        print("Initializing RAG Pipeline...")
        
        # Initialize retriever
        self.retriever = ComplaintRetriever(
            vector_store_type=vector_store_type,
            vector_store_path=vector_store_path,
            embedding_model=embedding_model
        )
        
        # Initialize generator
        self.generator = AnswerGenerator(
            model_name=llm_model
        )
        
        print("RAG Pipeline initialized successfully")
    
    def query(
        self,
        question: str,
        top_k: int = 5,
        filter_product: str = None
    ) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Answer a question using RAG.
        
        Args:
            question: User's question
            top_k: Number of chunks to retrieve
            filter_product: Optional product filter
            
        Returns:
            Tuple of (answer, retrieved_chunks)
        """
        # Step 1: Retrieve relevant chunks
        retrieved_chunks = self.retriever.retrieve(
            query=question,
            top_k=top_k,
            filter_product=filter_product
        )
        
        if not retrieved_chunks:
            return "No relevant information found.", []
        
        # Step 2: Generate answer
        answer = self.generator.generate(
            question=question,
            retrieved_chunks=retrieved_chunks
        )
        
        return answer, retrieved_chunks
