# Getting Started - Your First 30 Minutes

This guide will get you up and running quickly with the RAG Complaint Chatbot project.

## ⏱️ Quick Setup (10 minutes)

### 1. Verify Python Installation
```bash
python --version
# Should be Python 3.9 or higher
```

### 2. Create Virtual Environment
```bash
# Create venv
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# You should see (venv) in your prompt
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt

# This will take 5-10 minutes
# Go grab a coffee ☕
```

### 4. Verify Installation
```bash
python -c "import pandas; import torch; import sentence_transformers; print('✅ All dependencies installed!')"
```

## 📊 Get the Data (5 minutes)

### Option 1: Full Dataset (for Task 1)
1. Download CFPB complaint dataset from challenge resources
2. Save as `data/raw/complaints.csv`

### Option 2: Pre-built Embeddings (for Tasks 3-4)
1. Download `complaint_embeddings.parquet`
2. Save in `data/processed/`

## 🚀 Run Your First Task (15 minutes)

### Start with EDA Notebook

```bash
# Launch Jupyter
jupyter notebook

# Open: notebooks/01_eda_and_preprocessing.ipynb
```

**In the notebook:**
1. Run the first few cells to load data
2. Explore the dataset structure
3. See product distributions
4. Analyze narrative lengths

### Quick Test of Components

Create a test script `test_setup.py`:

```python
# test_setup.py
from src.data_loader import ComplaintDataLoader
from src.embeddings import EmbeddingGenerator
from src.chunking import TextChunker

print("Testing components...")

# Test text cleaning
loader = ComplaintDataLoader("dummy.csv")
text = "I AM WRITING TO FILE A COMPLAINT about my credit card"
cleaned = loader.clean_text(text)
print(f"✅ Text cleaning works: {cleaned}")

# Test chunking
chunker = TextChunker(chunk_size=50, chunk_overlap=10)
chunks = chunker.chunk_text("This is a test. " * 20)
print(f"✅ Chunking works: {len(chunks)} chunks created")

# Test embeddings (this will download the model first time)
print("Loading embedding model (first time only)...")
embedder = EmbeddingGenerator()
embedding = embedder.encode_query("test query")
print(f"✅ Embeddings work: shape {embedding.shape}")

print("\n🎉 All components working!")
```

Run it:
```bash
python test_setup.py
```

## 📋 Your First Hour Checklist

After setup, focus on understanding the project:

- [ ] ✅ Environment setup complete
- [ ] ✅ Dependencies installed
- [ ] ✅ Data downloaded
- [ ] ✅ Jupyter notebook running
- [ ] 📖 Read PROJECT_SUMMARY.md
- [ ] 📖 Read QUICKSTART.md
- [ ] 📖 Skim through src/ module files
- [ ] 🗂️ Open TODO.md and understand tasks
- [ ] 💬 Join #all-week7 Slack channel
- [ ] 📅 Mark key deadlines in calendar

## 🎯 Next Steps by Task

### For Task 1 (EDA & Preprocessing)
**Start here if:** You want to work through the full pipeline

**Next steps:**
1. Complete `notebooks/01_eda_and_preprocessing.ipynb`
2. Generate statistics and visualizations
3. Filter and clean the data
4. Save to `data/processed/filtered_complaints.csv`
5. Write 2-3 paragraph summary

**Time estimate:** 3-4 hours

### For Task 2 (Vector Store)
**Start here if:** Task 1 is complete

**Next steps:**
1. Open `notebooks/02_chunking_and_embedding.ipynb`
2. Create stratified sample
3. Experiment with chunking strategies
4. Build vector store
5. Test retrieval

**Alternative:** Use `scripts/build_vector_store.py`
```bash
python scripts/build_vector_store.py \
  --data_path data/processed/filtered_complaints.csv \
  --store_type chromadb \
  --sample_size 10000
```

**Time estimate:** 4-6 hours

### For Task 3 (RAG Pipeline)
**Start here if:** You have a vector store ready

**Next steps:**
1. Load vector store
2. Test retriever with queries
3. Implement prompt template
4. Add LLM generation
5. Create evaluation questions
6. Run evaluation and score results

**Quick test:**
```python
from src.rag_pipeline import RAGPipeline

rag = RAGPipeline(
    vector_store_type="chromadb",
    vector_store_path="vector_store/chromadb"
)

answer, sources = rag.query("Why are people unhappy with Credit Cards?")
print(answer)
```

**Time estimate:** 4-5 hours

### For Task 4 (UI)
**Start here if:** RAG pipeline is working

**Next steps:**
1. Test the basic app: `python app.py`
2. Customize the interface in `app.py`
3. Add features (filtering, history, etc.)
4. Test with various queries
5. Take screenshots

**Time estimate:** 2-3 hours

## 🆘 Common Issues & Solutions

### Issue: "pip install" fails
```bash
# Try upgrading pip first
python -m pip install --upgrade pip

# Install packages one at a time if needed
pip install pandas numpy matplotlib
pip install torch
pip install sentence-transformers
```

### Issue: Out of memory during embedding
**Solution:** Reduce batch size or sample size
```python
embedder.encode(texts, batch_size=8)  # Lower batch size
```

### Issue: Model download is slow
**Solution:** Models are cached. First download takes time but subsequent loads are fast.

### Issue: CUDA errors
**Solution:** Everything works on CPU too. Models will auto-detect.

### Issue: Jupyter kernel crashes
**Solution:** Restart kernel, reduce data size, or process in batches

## 💡 Pro Tips

1. **Commit Often:** After each major milestone
   ```bash
   git add .
   git commit -m "feat: complete task 1 EDA"
   ```

2. **Test as You Go:** Don't wait until the end
   ```bash
   pytest tests/ -v
   ```

3. **Document Decisions:** Keep notes on why you chose certain parameters

4. **Use Office Hours:** Don't struggle alone - ask facilitators

5. **Start Report Early:** Write sections as you complete tasks

## 📚 Key Files to Understand

| File | Purpose | When to Use |
|------|---------|-------------|
| `src/data_loader.py` | Data loading & cleaning | Task 1 |
| `src/chunking.py` | Text splitting | Task 2 |
| `src/embeddings.py` | Generate embeddings | Task 2 |
| `src/vector_store.py` | Vector DB operations | Task 2 |
| `src/retriever.py` | Semantic search | Task 3 |
| `src/generator.py` | LLM answer generation | Task 3 |
| `src/rag_pipeline.py` | End-to-end pipeline | Task 3 |
| `app.py` | Web interface | Task 4 |

## 🎓 Learning Resources

### Understanding RAG
- Search: "What is RAG in AI" on YouTube
- Read: Hugging Face RAG tutorial
- Watch: 10-minute RAG explanation videos

### Understanding Embeddings
- Concept: Converting text to numbers
- Tool: sentence-transformers library
- Visual: "Word embeddings explained"

### Understanding Vector Databases
- Purpose: Fast similarity search
- Options: ChromaDB (simpler) vs FAISS (faster)
- Concept: "Nearest neighbor search"

## ✅ Success Criteria

After your first session, you should be able to:
- ✅ Run the notebooks without errors
- ✅ Understand the RAG pipeline flow
- ✅ Know what each src/ module does
- ✅ Have started Task 1 or 2
- ✅ Know where to get help

## 🚀 Ready to Go?

Pick your starting point:
1. **Complete beginner?** → Start with PROJECT_SUMMARY.md
2. **Ready to code?** → Jump to Task 1 notebook
3. **Want quick results?** → Use pre-built vectors for Task 3
4. **Feeling confident?** → Build the full pipeline

**Remember:** The goal is learning, not just completion. Take time to understand each component.

---

**Questions?** Ask in #all-week7 Slack or attend office hours!

**Good luck! You've got this! 💪**
