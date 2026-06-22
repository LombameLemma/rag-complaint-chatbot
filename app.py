"""
RAG-Powered Complaint Analysis Chatbot
Interactive interface for querying customer complaints using RAG.
"""

import gradio as gr
import os
from typing import List, Tuple

# TODO: Import your RAG pipeline components
# from src.retriever import retrieve_relevant_chunks
# from src.generator import generate_answer
# from src.vector_store import load_vector_store


class ComplaintChatbot:
    """Main chatbot class for complaint analysis."""
    
    def __init__(self):
        """Initialize the chatbot with vector store and models."""
        # TODO: Load vector store
        # self.vector_store = load_vector_store("vector_store/")
        # TODO: Load embedding model
        # self.embedder = load_embedder()
        # TODO: Load LLM
        # self.llm = load_llm()
        pass
    
    def query(self, question: str, top_k: int = 5) -> Tuple[str, List[str]]:
        """
        Process a user question and return answer with sources.
        
        Args:
            question: User's question about complaints
            top_k: Number of relevant chunks to retrieve
            
        Returns:
            Tuple of (generated_answer, list_of_source_chunks)
        """
        # TODO: Implement RAG pipeline
        # 1. Retrieve relevant chunks
        # relevant_chunks = retrieve_relevant_chunks(question, top_k)
        
        # 2. Generate answer using LLM
        # answer = generate_answer(question, relevant_chunks)
        
        # 3. Return answer and sources
        # return answer, relevant_chunks
        
        # Placeholder response
        answer = "This is a placeholder. Implement your RAG pipeline here."
        sources = ["Source 1: Placeholder chunk", "Source 2: Placeholder chunk"]
        return answer, sources


def create_interface():
    """Create and configure the Gradio interface."""
    
    # Initialize chatbot
    chatbot = ComplaintChatbot()
    
    def process_query(question: str) -> Tuple[str, str]:
        """
        Process user query and format response.
        
        Args:
            question: User's question
            
        Returns:
            Tuple of (formatted_answer, formatted_sources)
        """
        if not question.strip():
            return "Please enter a question.", ""
        
        # Get answer and sources from chatbot
        answer, sources = chatbot.query(question)
        
        # Format sources for display
        formatted_sources = "\n\n".join([
            f"**Source {i+1}:**\n{source}"
            for i, source in enumerate(sources)
        ])
        
        return answer, formatted_sources
    
    # Create Gradio interface
    with gr.Blocks(title="CrediTrust Complaint Analysis Chatbot") as demo:
        gr.Markdown("""
        # 🏦 CrediTrust Financial - Complaint Analysis Chatbot
        
        Ask questions about customer complaints across our products:
        - Credit Cards
        - Personal Loans
        - Savings Accounts
        - Money Transfers
        
        **Example questions:**
        - "Why are people unhappy with Credit Cards?"
        - "What are the most common issues with Personal Loans?"
        - "Show me complaints about Money Transfer delays"
        """)
        
        with gr.Row():
            with gr.Column(scale=2):
                question_input = gr.Textbox(
                    label="Your Question",
                    placeholder="e.g., What are the main issues with Credit Cards?",
                    lines=2
                )
                
                with gr.Row():
                    submit_btn = gr.Button("Ask", variant="primary")
                    clear_btn = gr.Button("Clear")
                
                answer_output = gr.Textbox(
                    label="AI Answer",
                    lines=8,
                    interactive=False
                )
                
                sources_output = gr.Textbox(
                    label="Retrieved Sources",
                    lines=10,
                    interactive=False
                )
        
        # Event handlers
        submit_btn.click(
            fn=process_query,
            inputs=[question_input],
            outputs=[answer_output, sources_output]
        )
        
        clear_btn.click(
            fn=lambda: ("", "", ""),
            inputs=[],
            outputs=[question_input, answer_output, sources_output]
        )
        
        question_input.submit(
            fn=process_query,
            inputs=[question_input],
            outputs=[answer_output, sources_output]
        )
        
        gr.Markdown("""
        ---
        ### ℹ️ About
        This chatbot uses Retrieval-Augmented Generation (RAG) to provide evidence-backed answers
        about customer complaints. All responses are grounded in actual customer feedback.
        
        **Built with:** LangChain, ChromaDB/FAISS, Sentence Transformers, Gradio
        """)
    
    return demo


if __name__ == "__main__":
    # Create and launch the interface
    demo = create_interface()
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )
