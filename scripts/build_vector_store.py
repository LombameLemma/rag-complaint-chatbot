"""
Script to build vector store from processed complaint data.
Usage: python scripts/build_vector_store.py --data_path data/processed/filtered_complaints.csv
"""

import argparse
import pandas as pd
import sys
from pathlib import Path
from tqdm import tqdm

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.chunking import TextChunker
from src.embeddings import EmbeddingGenerator
from src.vector_store import ChromaDBStore, FAISSStore


def main():
    parser = argparse.ArgumentParser(description='Build vector store from complaint data')
    parser.add_argument('--data_path', type=str, required=True,
                       help='Path to processed complaints CSV')
    parser.add_argument('--store_type', type=str, default='chromadb',
                       choices=['chromadb', 'faiss'],
                       help='Type of vector store')
    parser.add_argument('--output_path', type=str, default='vector_store/',
                       help='Output directory for vector store')
    parser.add_argument('--chunk_size', type=int, default=500,
                       help='Chunk size in characters')
    parser.add_argument('--chunk_overlap', type=int, default=50,
                       help='Chunk overlap in characters')
    parser.add_argument('--embedding_model', type=str,
                       default='sentence-transformers/all-MiniLM-L6-v2',
                       help='Embedding model name')
    parser.add_argument('--sample_size', type=int, default=None,
                       help='Optional: sample size to process')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("Building Vector Store")
    print("=" * 60)
    print(f"Data path: {args.data_path}")
    print(f"Store type: {args.store_type}")
    print(f"Output path: {args.output_path}")
    print(f"Chunk size: {args.chunk_size}")
    print(f"Chunk overlap: {args.chunk_overlap}")
    print()
    
    # Load data
    print("Loading data...")
    df = pd.read_csv(args.data_path)
    print(f"Loaded {len(df)} complaints")
    
    # Sample if specified
    if args.sample_size and args.sample_size < len(df):
        df = df.sample(n=args.sample_size, random_state=42)
        print(f"Sampled {len(df)} complaints")
    
    # Initialize components
    print("\nInitializing components...")
    chunker = TextChunker(
        chunk_size=args.chunk_size,
        chunk_overlap=args.chunk_overlap
    )
    embedder = EmbeddingGenerator(args.embedding_model)
    
    if args.store_type == 'chromadb':
        vector_store = ChromaDBStore(args.output_path)
        vector_store.create_collection("complaints", overwrite=True)
    else:
        vector_store = FAISSStore(embedding_dim=embedder.get_embedding_dimension())
        vector_store.create_index()
    
    # Process complaints
    print("\nProcessing complaints...")
    texts, embeddings_list, metadatas, ids = [], [], [], []
    
    for idx, row in tqdm(df.iterrows(), total=len(df)):
        # Chunk text
        narrative = row.get('cleaned_narrative', row.get('Consumer complaint narrative', ''))
        
        if pd.isna(narrative) or not narrative.strip():
            continue
        
        chunks = chunker.chunk_with_metadata(
            narrative,
            {
                'complaint_id': str(row.get('Complaint ID', idx)),
                'product_category': row.get('Product', 'Unknown'),
                'product': row.get('Product', 'Unknown'),
                'issue': row.get('Issue', 'Unknown'),
                'sub_issue': row.get('Sub-issue', 'Unknown'),
                'company': row.get('Company', 'Unknown'),
                'state': row.get('State', 'Unknown'),
                'date_received': str(row.get('Date received', 'Unknown'))
            }
        )
        
        for chunk in chunks:
            texts.append(chunk['text'])
            metadatas.append(chunk)
            ids.append(f"{idx}_{chunk['chunk_index']}")
    
    print(f"\nGenerated {len(texts)} chunks")
    
    # Generate embeddings
    print("\nGenerating embeddings...")
    embeddings = embedder.encode(texts, batch_size=32, show_progress=True)
    
    # Add to vector store
    print("\nAdding to vector store...")
    if args.store_type == 'chromadb':
        vector_store.add_documents(texts, embeddings, metadatas, ids)
    else:
        vector_store.add_documents(texts, embeddings, metadatas)
        vector_store.save(args.output_path)
    
    print("\n" + "=" * 60)
    print("Vector store built successfully!")
    print(f"Total chunks indexed: {len(texts)}")
    print(f"Saved to: {args.output_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()
