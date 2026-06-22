# Project TODO List

## Task 1: EDA and Preprocessing ⏳
- [ ] Download CFPB complaint dataset
- [ ] Load data and perform initial exploration
- [ ] Analyze product distribution
- [ ] Calculate narrative length statistics
- [ ] Filter for 4 target products
- [ ] Remove empty narratives
- [ ] Clean and normalize text
- [ ] Save filtered_complaints.csv
- [ ] Document findings in report (2-3 paragraphs)

## Task 2: Chunking and Embeddings ⏳
- [ ] Create stratified sample (10K-15K complaints)
- [ ] Document sampling strategy
- [ ] Implement text chunking
- [ ] Experiment with chunk_size and chunk_overlap
- [ ] Choose and justify embedding model
- [ ] Generate embeddings for chunks
- [ ] Build vector store (ChromaDB or FAISS)
- [ ] Persist vector store to disk
- [ ] Add metadata to chunks
- [ ] Test retrieval with sample queries
- [ ] Document approach in report

## Task 3: RAG Pipeline and Evaluation ⏳
- [ ] Load pre-built full vector store
- [ ] Implement retriever function
- [ ] Design prompt template
- [ ] Implement generator with LLM
- [ ] Test end-to-end pipeline
- [ ] Create 5-10 evaluation questions
- [ ] Run evaluation and collect results
- [ ] Create evaluation table with scores
- [ ] Analyze what works and what doesn't
- [ ] Document findings in report

## Task 4: Interactive UI ⏳
- [ ] Choose UI framework (Gradio/Streamlit)
- [ ] Implement text input for questions
- [ ] Display generated answers
- [ ] Show source chunks below answers
- [ ] Add clear/reset button
- [ ] Optional: Implement streaming responses
- [ ] Test UI with various queries
- [ ] Take screenshots/GIF
- [ ] Document in report

## Documentation and Submission 📝
- [ ] Write introduction section
- [ ] Document technical choices
- [ ] Include evaluation results
- [ ] Add UI screenshots
- [ ] Write conclusion with challenges and learnings
- [ ] Format as Medium blog post
- [ ] Proofread and polish

## Interim Submission (Sunday, 21 Jun) 📅
- [ ] Complete Tasks 1 and 2
- [ ] Push to GitHub main branch
- [ ] Submit interim report
- [ ] Submit by 8:00 PM UTC

## Final Submission (Tuesday, 23 Jun) 📅
- [ ] Complete all 4 tasks
- [ ] Final report as Medium post
- [ ] All code on GitHub
- [ ] Submit by 8:00 PM UTC

## Optional Enhancements 🌟
- [ ] Add product filtering in UI
- [ ] Implement conversation history
- [ ] Add response streaming
- [ ] Create evaluation metrics dashboard
- [ ] Add more comprehensive tests
- [ ] Deploy to Hugging Face Spaces
- [ ] Add authentication
- [ ] Create API endpoint

## Notes
- Use GitHub Issues for task tracking
- Commit frequently with conventional commits
- Attend office hours for questions
- Communicate in #all-week7 Slack channel
