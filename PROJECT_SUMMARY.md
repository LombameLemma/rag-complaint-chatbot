# RAG Complaint Chatbot - Project Summary

## 🎯 Project Overview

**Project Name:** RAG-Powered Complaint Analysis Chatbot for CrediTrust Financial

**Objective:** Build an intelligent AI tool that transforms unstructured customer complaint data into actionable insights using Retrieval-Augmented Generation (RAG).

**Target Users:**
- Product Managers (e.g., Asha from Credit Cards team)
- Customer Support Teams
- Compliance & Risk Teams
- Executive Leadership

## 📊 Business Impact

### Key Performance Indicators (KPIs)
1. **Time Reduction:** From days → minutes to identify major complaint trends
2. **Self-Service:** Enable non-technical teams to get answers without data analysts
3. **Proactive Strategy:** Shift from reactive → proactive issue identification

### Products Covered
- Credit Cards
- Personal Loans
- Savings Accounts
- Money Transfers

## 🏗️ Architecture

### RAG Pipeline Components

```
User Question
     ↓
[1. Embedding] → Convert question to vector
     ↓
[2. Retrieval] → Search vector store for similar complaints
     ↓
[3. Context Assembly] → Gather top-k relevant chunks
     ↓
[4. Prompt Engineering] → Inject context into prompt template
     ↓
[5. Generation] → LLM generates evidence-backed answer
     ↓
Answer + Sources
```

### Technology Stack

**Data Processing:**
- pandas, numpy for data manipulation
- Custom text cleaning and normalization

**Embeddings:**
- sentence-transformers/all-MiniLM-L6-v2 (384-dim)
- PyTorch for model inference

**Vector Store:**
- ChromaDB (primary) for semantic search
- FAISS (alternative) for high-performance retrieval

**Text Chunking:**
- Custom TextChunker with overlap
- RecursiveCharacterTextSplitter for hierarchical splitting

**LLM:**
- Hugging Face Transformers
- Options: Mistral-7B, Llama, GPT-2

**UI:**
- Gradio for interactive web interface
- Streamlit (alternative option)

**Development:**
- pytest for unit testing
- GitHub Actions for CI/CD
- Black for code formatting

## 📁 Project Structure

```
rag-complaint-chatbot/
├── data/
│   ├── raw/              # CFPB dataset
│   └── processed/        # Filtered & cleaned data
├── vector_store/         # Persisted embeddings index
├── notebooks/            # Jupyter notebooks for exploration
├── src/                  # Core Python modules
│   ├── data_loader.py    # Data loading & preprocessing
│   ├── chunking.py       # Text chunking strategies
│   ├── embeddings.py     # Embedding generation
│   ├── vector_store.py   # ChromaDB/FAISS wrappers
│   ├── retriever.py      # Semantic search
│   ├── generator.py      # LLM answer generation
│   └── rag_pipeline.py   # End-to-end pipeline
├── scripts/              # Utility scripts
│   ├── build_vector_store.py
│   └── evaluate_rag.py
├── tests/                # Unit tests
├── app.py                # Gradio web interface
└── requirements.txt      # Python dependencies
```

## 📝 Four Main Tasks

### Task 1: EDA and Preprocessing
**Goal:** Understand and clean the complaint data

**Deliverables:**
- Data analysis notebook
- Cleaned dataset: `filtered_complaints.csv`
- 2-3 paragraph summary of findings

**Key Steps:**
1. Load CFPB dataset
2. Analyze distribution across products
3. Calculate narrative length statistics
4. Filter for 4 target products
5. Remove empty narratives
6. Clean text (lowercase, remove boilerplate, special chars)

### Task 2: Chunking and Embeddings
**Goal:** Build searchable vector index from sample data

**Deliverables:**
- Stratified sample (10K-15K complaints)
- Persisted vector store
- Report section justifying approach

**Key Steps:**
1. Create proportional sample across products
2. Implement chunking (size=500, overlap=50)
3. Generate embeddings with sentence-transformers
4. Build and persist ChromaDB/FAISS index
5. Attach metadata to each chunk

### Task 3: RAG Pipeline and Evaluation
**Goal:** Build and evaluate end-to-end RAG system

**Deliverables:**
- Working retriever + generator
- Evaluation table with 5-10 questions
- Quality analysis

**Key Steps:**
1. Load pre-built full vector store
2. Implement retriever with top-k search
3. Design prompt template
4. Integrate LLM for generation
5. Test with representative questions
6. Score and analyze results

### Task 4: Interactive UI
**Goal:** Build user-friendly interface for querying

**Deliverables:**
- Working Gradio/Streamlit app
- Screenshots/GIF
- Clear button and source display

**Key Features:**
- Text input for questions
- Generated answer display
- Source chunks for verification
- Clear/reset functionality
- Optional: Response streaming

## 📅 Timeline

**Wednesday, 17 Jun 2026**
- Challenge introduction
- Start Task 1

**Thursday-Friday**
- Complete Task 1
- Work on Task 2
- Attend tutorials

**Sunday, 21 Jun 2026 @ 8:00 PM UTC**
- **INTERIM SUBMISSION** (Tasks 1 & 2)

**Monday-Tuesday**
- Complete Tasks 3 & 4
- Write final report
- Polish and test

**Tuesday, 23 Jun 2026 @ 8:00 PM UTC**
- **FINAL SUBMISSION** (All tasks + blog post)

## 🎓 Learning Outcomes

### Technical Skills
- Vector database design and querying
- Text embedding and semantic search
- RAG architecture implementation
- Prompt engineering
- LLM integration
- UI development with Gradio/Streamlit

### Soft Skills
- Technical writing (blog post format)
- System evaluation and analysis
- GitHub collaboration
- Time management
- Problem-solving under deadlines

## 📚 Resources

### Documentation
- [QUICKSTART.md](QUICKSTART.md) - Quick setup guide
- [TODO.md](TODO.md) - Task checklist
- [EVALUATION_TEMPLATE.md](EVALUATION_TEMPLATE.md) - Evaluation guide
- [CONTRIBUTING.md](CONTRIBUTING.md) - Development guidelines

### External Resources
- ChromaDB: https://docs.trychroma.com/
- FAISS: https://github.com/facebookresearch/faiss
- Sentence Transformers: https://www.sbert.net/
- Gradio: https://www.gradio.app/docs

### Support
- Slack: #all-week7
- Office Hours: Mon-Fri, 08:00-15:00 UTC
- Facilitators: Kerod, Mahbubah, Feven

## ✅ Success Criteria

### Minimum Requirements
✓ Complete all 4 tasks
✓ Working RAG pipeline
✓ Interactive UI
✓ Evaluation with test questions
✓ Final report as Medium blog post
✓ Code on GitHub

### Excellence Indicators
⭐ High-quality evaluation with insights
⭐ Well-documented code
⭐ Comprehensive testing
⭐ Polished UI with good UX
⭐ Thoughtful analysis in report
⭐ Creative enhancements

## 🚀 Next Steps

1. **Setup Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

2. **Download Data**
   - Get CFPB dataset
   - Place in `data/raw/`

3. **Start with Task 1**
   - Open `notebooks/01_eda_and_preprocessing.ipynb`
   - Follow the notebook steps

4. **Track Progress**
   - Use TODO.md checklist
   - Create GitHub Issues
   - Commit regularly

5. **Ask for Help**
   - Office hours
   - Slack channel
   - Facilitator support

## 📌 Important Notes

- **Data Size:** Full dataset is 464K+ complaints
- **Compute:** Sample 10K-15K for Task 2, use pre-built for Tasks 3-4
- **Testing:** Run `pytest tests/` regularly
- **Version Control:** Commit after each major milestone
- **Documentation:** Write as you go, don't leave for last day

---

**Good luck! Build something awesome! 🚀**
