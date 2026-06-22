# RAG-Powered Complaint Analysis Chatbot

## Building a RAG-Powered Chatbot to Turn Customer Feedback into Actionable Insights

### Overview
This project builds an intelligent complaint-answering chatbot for CrediTrust Financial that empowers product, support, and compliance teams to understand customer pain points across four major product categories:
- Credit Cards
- Personal Loans
- Savings Accounts
- Money Transfers

### Business Need
CrediTrust Financial receives thousands of customer complaints per month. This AI tool transforms raw, unstructured complaint data into a strategic asset, enabling stakeholders to ask direct questions and receive synthesized, evidence-backed answers in seconds.

### Key Performance Indicators (KPIs)
1. Reduce time to identify major complaint trends from days to minutes
2. Empower non-technical teams to get answers without needing a data analyst
3. Shift from reactive problem-solving to proactive issue identification

### Project Structure
```
rag-complaint-chatbot/
├── .vscode/
│   └── settings.json
├── .github/
│   └── workflows/
│       └── unittests.yml
├── data/
│   ├── raw/
│   └── processed/
├── vector_store/              # Persisted FAISS/ChromaDB index
├── notebooks/
│   ├── __init__.py
│   └── README.md
├── src/
│   ├── __init__.py
├── tests/
│   ├── __init__.py
├── app.py                     # Gradio/Streamlit interface
├── requirements.txt
├── README.md
└── .gitignore
```

### Tasks

#### Task 1: Exploratory Data Analysis and Data Preprocessing
- Load and analyze CFPB complaint dataset
- Filter for specified products
- Clean and normalize text narratives
- **Deliverable**: Cleaned dataset in `data/processed/filtered_complaints.csv`

#### Task 2: Text Chunking, Embedding, and Vector Store Indexing
- Create stratified sample (10K-15K complaints)
- Implement text chunking strategy
- Generate embeddings using sentence-transformers
- Build vector store (FAISS or ChromaDB)
- **Deliverable**: Persisted vector store in `vector_store/`

#### Task 3: Building the RAG Core Logic and Evaluation
- Load pre-built vector store
- Implement retriever and generator
- Design prompt templates
- Qualitative evaluation with test questions
- **Deliverable**: RAG pipeline modules and evaluation table

#### Task 4: Creating an Interactive Chat Interface
- Build Gradio or Streamlit interface
- Display generated answers with source chunks
- Implement clear/reset functionality
- **Deliverable**: `app.py` with working UI

### Installation

```bash
pip install -r requirements.txt
```

### Usage

```bash
# Run the chatbot interface
python app.py
```

### Data Sources
- **Full CFPB Dataset**: Complete complaint dataset for EDA and preprocessing
- **Pre-built Embeddings**: `complaint_embeddings.parquet` for RAG pipeline

### Technologies Used
- **Vector Database**: ChromaDB / FAISS
- **Embedding Model**: all-MiniLM-L6-v2 (384 dimensions)
- **LLM**: Hugging Face models (Mistral/Llama)
- **Framework**: LangChain
- **UI**: Gradio / Streamlit
- **Data Processing**: Pandas, NumPy

### Timeline
- **Challenge Introduction**: Wednesday, 17 Jun 2026
- **Interim Submission**: Sunday, 21 Jun 2026, 8:00 PM UTC
- **Final Submission**: Tuesday, 23 Jun 2026, 8:00 PM UTC

### Team
- **Facilitators**: Kerod, Mahbubah, Feven
- **Support**: Slack #all-week7, Office Hours Mon-Fri 08:00-15:00 UTC

### Key Features
- Semantic search over 464K+ complaints
- Multi-product querying and filtering
- Evidence-backed AI responses
- User-friendly interface for non-technical teams

### Evaluation Metrics
- Retrieval quality (top-k relevance)
- Answer accuracy and groundedness
- User trust (source display)
- Response time

### License
Educational project for 10 Academy training program

### Authors
[Your Name]

---
*This project is part of the 10 Academy Week 7 Challenge: Intelligent Complaint Analysis for Financial Services*
