.PHONY: help install install-dev lint format test coverage clean build docs

help:
	@echo "PassGuard Development Commands"
	@echo "=============================="
	@echo "make install       - Install package"
	@echo "make install-dev   - Install with development dependencies"
	@echo "make lint          - Run linting checks"
	@echo "make format        - Format code with black and isort"
	@echo "make test          - Run tests"
	@echo "make coverage      - Run tests with coverage report"
	@echo "make type-check    - Run type checking with mypy"
	@echo "make clean         - Remove build artifacts"
	@echo "make build         - Build distribution packages"
	@echo "make docs          - Build documentation"

install:
	pip install -e .

install-dev:
	pip install -e ".[dev,docs]"

lint:
	flake8 passguard tests
	pylint passguard

format:
	black passguard tests
	isort passguard tests

type-check:
	mypy passguard

test:
	pytest tests/

coverage:
	pytest tests/ --cov=passguard --cov-report=html --cov-report=term-missing

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type d -name __pycache__ -exec rm -rf {} +

build: clean
	python -m build

docs:
	cd docs && make html

all: install-dev format lint type-check test
