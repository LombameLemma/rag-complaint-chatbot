"""
Script to evaluate RAG pipeline with test questions.
Usage: python scripts/evaluate_rag.py
"""

import sys
from pathlib import Path
from typing import List, Dict
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.rag_pipeline import RAGPipeline


# Test questions for evaluation
TEST_QUESTIONS = [
    "Why are people unhappy with Credit Cards?",
    "What are the most common issues with Personal Loans?",
    "Show me complaints about Money Transfer delays",
    "What problems do customers face with Savings Accounts?",
    "What are the main billing disputes for Credit Cards?",
    "Why do people complain about loan approval processes?",
    "What issues are reported with account closures?",
    "What are customers saying about fees and charges?"
]


def evaluate_rag_pipeline(
    vector_store_type: str = "chromadb",
    vector_store_path: str = "vector_store/",
    top_k: int = 5
):
    """
    Evaluate RAG pipeline with predefined questions.
    
    Args:
        vector_store_type: Type of vector store
        vector_store_path: Path to vector store
        top_k: Number of chunks to retrieve
    """
    print("=" * 80)
    print("RAG Pipeline Evaluation")
    print("=" * 80)
    print()
    
    # Initialize pipeline
    print("Initializing RAG pipeline...")
    try:
        rag = RAGPipeline(
            vector_store_type=vector_store_type,
            vector_store_path=vector_store_path
        )
    except Exception as e:
        print(f"Error initializing pipeline: {e}")
        return
    
    print("\nRunning evaluation questions...\n")
    
    # Store results
    results = []
    
    # Evaluate each question
    for i, question in enumerate(TEST_QUESTIONS, 1):
        print(f"\n{'='*80}")
        print(f"Question {i}/{len(TEST_QUESTIONS)}")
        print(f"{'='*80}")
        print(f"Q: {question}")
        print()
        
        try:
            # Query pipeline
            answer, sources = rag.query(
                question=question,
                top_k=top_k
            )
            
            print(f"A: {answer}")
            print()
            print("Retrieved Sources:")
            print("-" * 80)
            
            for j, source in enumerate(sources[:3], 1):  # Show top 3 sources
                text = source['text']
                metadata = source.get('metadata', {})
                score = source.get('score', 0)
                
                product = metadata.get('product_category', 'Unknown')
                issue = metadata.get('issue', 'Unknown')
                
                print(f"\nSource {j} (Score: {score:.3f})")
                print(f"Product: {product} | Issue: {issue}")
                print(f"Text: {text[:200]}...")
            
            # Store result
            results.append({
                'question': question,
                'answer': answer,
                'num_sources': len(sources),
                'avg_score': sum(s.get('score', 0) for s in sources) / len(sources) if sources else 0
            })
            
        except Exception as e:
            print(f"Error processing question: {e}")
            results.append({
                'question': question,
                'answer': f"ERROR: {e}",
                'num_sources': 0,
                'avg_score': 0
            })
    
    # Summary
    print("\n" + "=" * 80)
    print("EVALUATION SUMMARY")
    print("=" * 80)
    
    df_results = pd.DataFrame(results)
    print(f"\nTotal questions: {len(results)}")
    print(f"Average sources per question: {df_results['num_sources'].mean():.1f}")
    print(f"Average retrieval score: {df_results['avg_score'].mean():.3f}")
    
    # Save results
    output_path = "evaluation_results.csv"
    df_results.to_csv(output_path, index=False)
    print(f"\nResults saved to: {output_path}")
    
    return results


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Evaluate RAG pipeline')
    parser.add_argument('--store_type', type=str, default='chromadb',
                       choices=['chromadb', 'faiss'],
                       help='Type of vector store')
    parser.add_argument('--store_path', type=str, default='vector_store/',
                       help='Path to vector store')
    parser.add_argument('--top_k', type=int, default=5,
                       help='Number of chunks to retrieve')
    
    args = parser.parse_args()
    
    evaluate_rag_pipeline(
        vector_store_type=args.store_type,
        vector_store_path=args.store_path,
        top_k=args.top_k
    )
