# Quick Start Guide

## Getting Started with RAG Complaint Chatbot

### Prerequisites
- Python 3.9 or higher
- pip package manager
- Git

### Step 1: Setup Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Download Data

1. Download the CFPB complaint dataset from the challenge resources
2. Place the data file in `data/raw/complaints.csv`

Alternatively, download the pre-built embeddings:
- Place `complaint_embeddings.parquet` in `data/processed/`

### Step 3: Run Task 1 - EDA and Preprocessing

```bash
# Open Jupyter notebook
jupyter notebook notebooks/01_eda_and_preprocessing.ipynb
```

Or run the preprocessing script:

```python
from src.data_loader import ComplaintDataLoader

# Load and preprocess data
loader = ComplaintDataLoader("data/raw/complaints.csv")
df = loader.load_data()
df_clean = loader.preprocess(df)

# Save processed data
loader.save_processed_data(df_clean, "data/processed/filtered_complaints.csv")
```

### Step 4: Run Task 2 - Build Vector Store

```python
from src.data_loader import ComplaintDataLoader
from src.chunking import TextChunker
from src.embeddings import EmbeddingGenerator
from src.vector_store import ChromaDBStore
import pandas as pd

# Load preprocessed data
df = pd.read_csv("data/processed/filtered_complaints.csv")

# Create stratified sample
loader = ComplaintDataLoader("dummy.csv")
sample_df = loader.create_stratified_sample(df, n_samples=10000)

# Initialize components
chunker = TextChunker(chunk_size=500, chunk_overlap=50)
embedder = EmbeddingGenerator()
vector_store = ChromaDBStore("vector_store/chromadb")

# Create collection
vector_store.create_collection("complaints", overwrite=True)

# Process and index
texts, embeddings, metadatas, ids = [], [], [], []

for idx, row in sample_df.iterrows():
    # Chunk text
    chunks = chunker.chunk_with_metadata(
        row['cleaned_narrative'],
        {
            'complaint_id': str(row.get('Complaint ID', idx)),
            'product_category': row['Product'],
            'issue': row.get('Issue', 'Unknown')
        }
    )
    
    for chunk in chunks:
        texts.append(chunk['text'])
        metadatas.append(chunk)
        ids.append(f"{idx}_{chunk['chunk_index']}")

# Generate embeddings
embeddings = embedder.encode(texts)

# Add to vector store
vector_store.add_documents(texts, embeddings, metadatas, ids)
```

### Step 5: Run Task 3 - Test RAG Pipeline

```python
from src.rag_pipeline import RAGPipeline

# Initialize pipeline
rag = RAGPipeline(
    vector_store_type="chromadb",
    vector_store_path="vector_store/chromadb"
)

# Ask a question
question = "Why are people unhappy with Credit Cards?"
answer, sources = rag.query(question, top_k=5)

print("Answer:", answer)
print("\nSources:")
for i, source in enumerate(sources, 1):
    print(f"{i}. {source['text'][:200]}...")
```

### Step 6: Run Task 4 - Launch UI

```bash
python app.py
```

Then open your browser to `http://localhost:7860`

## Testing

Run unit tests:

```bash
pytest tests/ -v
```

Run with coverage:

```bash
pytest tests/ --cov=src --cov-report=html
```

## Common Issues

### Issue: Out of Memory
**Solution:** Reduce batch size or use smaller sample

### Issue: CUDA not available
**Solution:** Models will automatically fall back to CPU

### Issue: Model download slow
**Solution:** Models are cached in `~/.cache/huggingface/`

## Next Steps

1. Complete Task 1 EDA in notebook
2. Build vector store with your data sample
3. Evaluate RAG pipeline with test questions
4. Customize UI and add features
5. Write final report

## Resources

- [Project README](README.md)
- [Notebooks](notebooks/)
- [Challenge Document](../challenge.md)
