# Contributing to RAG Complaint Chatbot

Thank you for considering contributing to this project!

## Development Setup

1. Fork the repository
2. Clone your fork
3. Create a virtual environment
4. Install dependencies including dev tools:
   ```bash
   pip install -r requirements.txt
   pip install pytest pytest-cov black flake8
   ```

## Code Style

- Follow PEP 8 guidelines
- Use Black for code formatting: `black src/ tests/`
- Maximum line length: 88 characters
- Use type hints where appropriate

## Testing

- Write unit tests for new features
- Ensure all tests pass: `pytest tests/`
- Maintain test coverage above 80%
- Run tests with coverage: `pytest tests/ --cov=src`

## Git Workflow

1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Make your changes
3. Write/update tests
4. Commit with conventional commits:
   - `feat: add new feature`
   - `fix: fix bug`
   - `docs: update documentation`
   - `test: add tests`
   - `refactor: refactor code`
5. Push to your fork
6. Create a Pull Request

## Pull Request Guidelines

- Provide clear description of changes
- Reference any related issues
- Ensure CI/CD tests pass
- Update documentation if needed
- Add entry to CHANGELOG.md

## Documentation

- Update README.md for user-facing changes
- Add docstrings to all functions and classes
- Follow Google docstring format
- Update notebooks if data flow changes

## Questions?

Contact facilitators on Slack #all-week7
