"""
Answer generation module using LLMs.
"""

from typing import List, Dict, Any
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch


class AnswerGenerator:
    """Generates answers using retrieved context and an LLM."""
    
    DEFAULT_PROMPT_TEMPLATE = """You are a financial analyst assistant for CrediTrust Financial. 
Your task is to answer questions about customer complaints using the provided context.

Instructions:
- Use ONLY the provided complaint excerpts to formulate your answer
- If the context doesn't contain enough information, state that clearly
- Be specific and cite patterns you observe in the complaints
- Keep your answer concise and actionable

Context:
{context}

Question: {question}

Answer:"""
    
    def __init__(
        self,
        model_name: str = "mistralai/Mistral-7B-Instruct-v0.2",
        device: str = None,
        max_new_tokens: int = 300
    ):
        """
        Initialize answer generator.
        
        Args:
            model_name: Hugging Face model name
            device: Device to run on
            max_new_tokens: Maximum tokens to generate
        """
        self.model_name = model_name
        self.max_new_tokens = max_new_tokens
        
        # Auto-detect device
        if device is None:
            device = "cuda" if torch.cuda.is_available() else "cpu"
        self.device = device
        
        print(f"Loading LLM: {model_name}")
        print(f"Using device: {self.device}")
        
        # Initialize pipeline
        try:
            self.pipeline = pipeline(
                "text-generation",
                model=model_name,
                device=0 if self.device == "cuda" else -1,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32
            )
            print("Model loaded successfully")
        except Exception as e:
            print(f"Error loading model: {e}")
            print("Falling back to smaller model...")
            self.pipeline = pipeline(
                "text-generation",
                model="gpt2",
                device=-1
            )
    
    def generate(
        self,
        question: str,
        retrieved_chunks: List[Dict[str, Any]],
        prompt_template: str = None
    ) -> str:
        """
        Generate answer given question and retrieved context.
        
        Args:
            question: User's question
            retrieved_chunks: List of retrieved chunk dictionaries
            prompt_template: Optional custom prompt template
            
        Returns:
            Generated answer
        """
        # Use default template if none provided
        if prompt_template is None:
            prompt_template = self.DEFAULT_PROMPT_TEMPLATE
        
        # Format context from retrieved chunks
        context = self._format_context(retrieved_chunks)
        
        # Create prompt
        prompt = prompt_template.format(
            context=context,
            question=question
        )
        
        # Generate response
        try:
            outputs = self.pipeline(
                prompt,
                max_new_tokens=self.max_new_tokens,
                do_sample=True,
                temperature=0.7,
                top_p=0.9,
                pad_token_id=self.pipeline.tokenizer.eos_token_id
            )
            
            # Extract generated text
            generated_text = outputs[0]['generated_text']
            
            # Remove the prompt from the output
            answer = generated_text[len(prompt):].strip()
            
            return answer
            
        except Exception as e:
            return f"Error generating answer: {str(e)}"
    
    def _format_context(self, chunks: List[Dict[str, Any]], max_chunks: int = 5) -> str:
        """
        Format retrieved chunks into context string.
        
        Args:
            chunks: List of chunk dictionaries
            max_chunks: Maximum chunks to include
            
        Returns:
            Formatted context string
        """
        context_parts = []
        
        for i, chunk in enumerate(chunks[:max_chunks], 1):
            text = chunk['text']
            metadata = chunk.get('metadata', {})
            
            product = metadata.get('product_category', 'Unknown')
            issue = metadata.get('issue', 'Unknown')
            
            context_parts.append(
                f"[Complaint {i}] Product: {product} | Issue: {issue}\n{text}"
            )
        
        return "\n\n".join(context_parts)
