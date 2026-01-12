.PHONY: help install install-dev test test-cov clean format lint type-check all run-examples

# Default target
help:
	@echo "CaseShift - Available Commands"
	@echo "==============================="
	@echo ""
	@echo "Development:"
	@echo "  make install       - Install package in editable mode"
	@echo "  make install-dev   - Install package with dev dependencies"
	@echo "  make clean         - Remove build artifacts and cache files"
	@echo ""
	@echo "Testing:"
	@echo "  make test          - Run tests with pytest"
	@echo "  make test-cov      - Run tests with coverage report"
	@echo "  make test-watch    - Run tests in watch mode (requires pytest-watch)"
	@echo ""
	@echo "Code Quality:"
	@echo "  make format        - Format code with black"
	@echo "  make lint          - Run flake8 linter"
	@echo "  make type-check    - Run mypy type checker"
	@echo "  make all           - Run format, lint, type-check, and test"
	@echo ""
	@echo "Examples:"
	@echo "  make run-examples  - Run all example scripts"
	@echo ""
	@echo "Usage:"
	@echo "  make demo          - Quick demo of caseshift"

# Installation targets
install:
	pip install -e .

install-dev:
	pip install -r requirements-dev.txt
	pip install -e .

# Testing targets
test:
	pytest

test-cov:
	pytest --cov=caseshift --cov-report=term-missing --cov-report=html
	@echo ""
	@echo "Coverage report generated in htmlcov/index.html"

test-watch:
	pytest-watch

# Code quality targets
format:
	black src/ tests/ examples/*.py
	@echo "Code formatted with black"

lint:
	flake8 src/ tests/ --max-line-length=100 --exclude=__pycache__
	@echo "Linting complete"

type-check:
	mypy src/ --ignore-missing-imports
	@echo "Type checking complete"

# Clean targets
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf htmlcov/
	rm -rf .coverage
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	@echo "Cleaned build artifacts and cache files"

# Combined target
all: format lint type-check test
	@echo ""
	@echo "✅ All checks passed!"

# Examples
run-examples:
	@echo "Running Python API examples..."
	python examples/api_usage.py
	@echo ""
	@echo "Running batch conversion examples..."
	bash examples/batch_conversion.sh
	@echo ""
	@echo "✅ Examples completed!"

# Quick demo
demo:
	@echo "=== CaseShift Quick Demo ==="
	@echo ""
	@echo "1. Basic conversion:"
	caseshift myVariableName --to snake
	@echo ""
	@echo "2. Detect case style:"
	caseshift HTTPSConnection --to kebab --detect
	@echo ""
	@echo "3. Multiple conversions:"
	@echo "firstName\nlastName\nemailAddress" | caseshift --to kebab --batch
	@echo ""
	@echo "✅ Demo complete! Try 'caseshift --interactive' for interactive mode"

# Development workflow
dev: install-dev
	@echo "Development environment ready!"
	@echo "Run 'make test' to run tests"
	@echo "Run 'make demo' for a quick demo"
