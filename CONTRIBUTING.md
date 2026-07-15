# Contributing to PassGuard

Thank you for your interest in contributing to PassGuard! This document provides guidelines and instructions for contributing.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/yourusername/passguard.git
   cd passguard
   ```
3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install development dependencies:
   ```bash
   pip install -e ".[dev]"
   ```

## Development Workflow

### Code Style

We follow PEP 8 with the following tools:
- **Black** for code formatting
- **isort** for import sorting
- **flake8** for linting
- **mypy** for type checking

Format your code before submitting:
```bash
black .
isort .
flake8 .
mypy passguard
```

### Running Tests

Run tests with pytest:
```bash
pytest
pytest --cov  # With coverage report
```

### Making Changes

1. Create a new branch for your feature:
   ```bash
   git checkout -b feature/your-feature-name
   ```
2. Make your changes
3. Add tests for new functionality
4. Run tests and linting
5. Commit with a clear message:
   ```bash
   git commit -m "Add feature: clear description"
   ```
6. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
7. Create a Pull Request

## Pull Request Process

1. Update the README if needed
2. Add tests for new features
3. Ensure all tests pass
4. Follow the code style guidelines
5. Fill out the PR template
6. Request review from maintainers

## Bug Reports

Create an issue with:
- Clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Python version and OS information

## Feature Requests

Describe the feature and use cases clearly.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing!
