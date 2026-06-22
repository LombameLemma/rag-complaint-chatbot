# 📚 Documentation Index

Welcome to the RAG Complaint Chatbot project! This index helps you find the right documentation for your needs.

## 🎯 Start Here

| Document | Purpose | Time to Read |
|----------|---------|--------------|
| [GETTING_STARTED.md](GETTING_STARTED.md) | **Your first 30 minutes** - Setup and quick start | 10 min |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | **Complete overview** - Architecture, tech stack, timeline | 15 min |
| [README.md](README.md) | **Official project README** - Installation and usage | 5 min |

## 📖 By Your Goal

### "I want to understand the project"
1. Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - High-level overview
2. Skim [README.md](README.md) - Technical details
3. Review [TODO.md](TODO.md) - See what needs to be done

### "I want to start coding"
1. Follow [GETTING_STARTED.md](GETTING_STARTED.md) - Environment setup
2. Check [QUICKSTART.md](QUICKSTART.md) - Code examples
3. Open notebooks in `notebooks/` - Hands-on tutorials

### "I want to complete Task X"
- **Task 1 (EDA)**: `notebooks/01_eda_and_preprocessing.ipynb`
- **Task 2 (Vectors)**: `notebooks/02_chunking_and_embedding.ipynb`
- **Task 3 (RAG)**: [EVALUATION_TEMPLATE.md](EVALUATION_TEMPLATE.md) + `scripts/evaluate_rag.py`
- **Task 4 (UI)**: `app.py` + Gradio docs

### "I need help with evaluation"
1. Read [EVALUATION_TEMPLATE.md](EVALUATION_TEMPLATE.md)
2. Run `python scripts/evaluate_rag.py`
3. Use the scoring rubric provided

### "I want to contribute"
1. Read [CONTRIBUTING.md](CONTRIBUTING.md) - Development guidelines
2. Check `.github/ISSUE_TEMPLATE/` - Issue templates
3. Follow conventional commits format

## 📁 File Organization

### Core Documentation
```
├── INDEX.md (this file)          ← Navigation hub
├── GETTING_STARTED.md            ← First steps
├── PROJECT_SUMMARY.md            ← Complete overview
├── README.md                     ← Official README
├── QUICKSTART.md                 ← Quick reference
├── TODO.md                       ← Task checklist
└── EVALUATION_TEMPLATE.md        ← Evaluation guide
```

### Development Docs
```
├── CONTRIBUTING.md               ← Development guidelines
├── LICENSE                       ← MIT license
└── .env.example                  ← Environment variables template
```

### Code Documentation
```
src/
├── data_loader.py               ← Data loading & preprocessing
├── chunking.py                  ← Text splitting strategies
├── embeddings.py                ← Embedding generation
├── vector_store.py              ← ChromaDB/FAISS wrappers
├── retriever.py                 ← Semantic search
├── generator.py                 ← LLM generation
└── rag_pipeline.py              ← End-to-end pipeline
```

### Notebooks
```
notebooks/
├── 01_eda_and_preprocessing.ipynb      ← Task 1
├── 02_chunking_and_embedding.ipynb     ← Task 2
└── README.md                            ← Notebook guide
```

### Scripts
```
scripts/
├── build_vector_store.py        ← Automate vector store creation
└── evaluate_rag.py              ← Run evaluation suite
```

## 🔍 Quick Search

### By Topic

**Setup & Installation**
- Environment setup → [GETTING_STARTED.md](GETTING_STARTED.md)
- Dependencies → `requirements.txt`
- Configuration → `.env.example`

**Data Processing**
- EDA → `notebooks/01_eda_and_preprocessing.ipynb`
- Cleaning → `src/data_loader.py`
- Chunking → `src/chunking.py`

**Embeddings & Search**
- Generate embeddings → `src/embeddings.py`
- Vector stores → `src/vector_store.py`
- Retrieval → `src/retriever.py`

**RAG Pipeline**
- Full pipeline → `src/rag_pipeline.py`
- LLM generation → `src/generator.py`
- Evaluation → `scripts/evaluate_rag.py`

**User Interface**
- Gradio app → `app.py`
- Customization → Edit `app.py`

**Testing**
- Unit tests → `tests/`
- Run tests → `pytest tests/`
- CI/CD → `.github/workflows/unittests.yml`

## 📅 By Timeline

### Day 1 (Wednesday)
- Read: PROJECT_SUMMARY.md, GETTING_STARTED.md
- Do: Environment setup, download data
- Start: Task 1 notebook

### Day 2-4 (Thu-Sat)
- Complete: Tasks 1 & 2
- Read: EVALUATION_TEMPLATE.md
- Prepare: Interim submission

### Day 5 (Sunday) - Interim Deadline
- Submit: Tasks 1 & 2 complete
- Read: Generator and RAG docs
- Plan: Tasks 3 & 4

### Day 6-7 (Mon-Tue)
- Complete: Tasks 3 & 4
- Write: Final report
- Polish: Code and documentation

### Day 7 (Tuesday) - Final Deadline
- Submit: Complete project

## 🆘 Troubleshooting

**Installation Issues**
- Check: Python version (3.9+)
- Try: `pip install --upgrade pip`
- See: GETTING_STARTED.md common issues

**Code Errors**
- Run: `pytest tests/` to verify setup
- Check: Module imports work
- Ask: #all-week7 Slack channel

**Understanding Issues**
- Re-read: PROJECT_SUMMARY.md architecture section
- Watch: RAG explanation videos
- Attend: Office hours Mon-Fri 08:00-15:00 UTC

## 📞 Support

### Documentation
- This index
- Individual docs listed above
- Inline code comments
- Docstrings in all modules

### Community
- **Slack:** #all-week7
- **Office Hours:** Mon-Fri, 08:00-15:00 UTC
- **Facilitators:** Kerod, Mahbubah, Feven

### External Resources
- [ChromaDB Docs](https://docs.trychroma.com/)
- [FAISS Guide](https://github.com/facebookresearch/faiss/wiki)
- [Sentence Transformers](https://www.sbert.net/)
- [Gradio Docs](https://www.gradio.app/docs)
- [LangChain Docs](https://python.langchain.com/docs/)

## ✅ Documentation Checklist

Use this to track what you've read:

- [ ] INDEX.md (this file)
- [ ] GETTING_STARTED.md - First steps
- [ ] PROJECT_SUMMARY.md - Overview
- [ ] README.md - Project README
- [ ] QUICKSTART.md - Quick reference
- [ ] TODO.md - Task list
- [ ] EVALUATION_TEMPLATE.md - Evaluation guide
- [ ] Notebooks README
- [ ] CONTRIBUTING.md (if contributing)

## 🎓 Learning Path

### Beginner Path
1. PROJECT_SUMMARY.md - Understand the big picture
2. GETTING_STARTED.md - Setup your environment
3. Task 1 notebook - Start with data exploration
4. QUICKSTART.md - Learn code patterns
5. Progress through tasks sequentially

### Fast Track
1. GETTING_STARTED.md - Quick setup
2. QUICKSTART.md - Code examples
3. Use pre-built vector store
4. Jump to Task 3
5. Polish and submit

### Deep Learning Path
1. Read all documentation
2. Complete all tasks from scratch
3. Add comprehensive tests
4. Implement enhancements
5. Write detailed report

## 🌟 Best Practices

1. **Read documentation before coding**
2. **Follow the task order (1→2→3→4)**
3. **Test frequently** (`pytest tests/`)
4. **Commit after each task** (git)
5. **Write report sections as you complete tasks**
6. **Ask questions early** (don't wait until deadline)

---

**Need help finding something?**
- Use Ctrl+F to search this index
- Check the "Quick Search" section above
- Ask in Slack #all-week7

**Ready to start?** → [GETTING_STARTED.md](GETTING_STARTED.md)
