.PHONY: help install test clean lint format run build-vector evaluate

help:
	@echo "Available commands:"
	@echo "  make install        - Install dependencies"
	@echo "  make test          - Run unit tests"
	@echo "  make lint          - Run code linting"
	@echo "  make format        - Format code with black"
	@echo "  make run           - Run the Gradio app"
	@echo "  make clean         - Clean temporary files"
	@echo "  make build-vector  - Build vector store"
	@echo "  make evaluate      - Evaluate RAG pipeline"

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v --cov=src --cov-report=html

lint:
	flake8 src/ tests/ --max-line-length=88

format:
	black src/ tests/ scripts/

run:
	python app.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache htmlcov .coverage

build-vector:
	python scripts/build_vector_store.py --data_path data/processed/filtered_complaints.csv

evaluate:
	python scripts/evaluate_rag.py
