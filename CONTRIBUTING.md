# Contributing to caseshift

Thank you for your interest in contributing to caseshift! This document provides guidelines and instructions for contributing.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [How to Contribute](#how-to-contribute)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)

## Code of Conduct

Be respectful, inclusive, and professional. We're all here to make great software together.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally
3. Set up the development environment
4. Create a new branch for your feature or bugfix
5. Make your changes
6. Test your changes
7. Submit a pull request

## Development Setup

### Prerequisites

- Python 3.8 or higher
- pip
- git

### Installation

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/caseshift.git
cd caseshift

# Add the upstream repository
git remote add upstream https://github.com/ORIGINAL_OWNER/caseshift.git

# Create a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements-dev.txt

# Install the package in editable mode
pip install -e .
```

### Verify Installation

```bash
# Run tests
pytest

# Check the CLI works
caseshift myVariable --to snake
```

## How to Contribute

### Reporting Bugs

Before creating a bug report:
- Check the existing issues to avoid duplicates
- Collect information about the bug (Python version, OS, error messages)

When creating a bug report, include:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected behavior vs actual behavior
- Error messages and stack traces
- Python version and operating system

### Suggesting Enhancements

Enhancement suggestions are welcome! Please:
- Use a clear, descriptive title
- Provide a detailed description of the proposed enhancement
- Explain why this enhancement would be useful
- Include examples of how the feature would be used

### Code Contributions

Good first contributions:
- Fix typos in documentation
- Add tests for uncovered code
- Improve error messages
- Add new case conversion styles
- Optimize existing converters

## Coding Standards

### Python Style Guide

We follow PEP 8 with some modifications:

- **Line length**: 100 characters maximum
- **Indentation**: 4 spaces (no tabs)
- **Quotes**: Double quotes for strings, single quotes for dict keys
- **Imports**: Organized in groups (stdlib, third-party, local)

### Code Formatting

We use `black` for code formatting:

```bash
# Format all code
black src/ tests/

# Check formatting without making changes
black --check src/ tests/
```

### Type Hints

Use type hints for all function signatures:

```python
def convert_case(text: str, target: str) -> str:
    """Convert text to target case style."""
    pass
```

### Docstrings

All public functions must have docstrings following Google style:

```python
def my_function(param1: str, param2: int) -> bool:
    """Brief description of function.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value

    Raises:
        ValueError: When and why this is raised

    Examples:
        >>> my_function("test", 42)
        True
    """
    pass
```

### Naming Conventions

- **Functions/variables**: `snake_case`
- **Classes**: `PascalCase`
- **Constants**: `UPPER_SNAKE_CASE`
- **Private functions**: `_leading_underscore`

## Testing

### Writing Tests

- Write tests for all new features
- Maintain or improve code coverage
- Use descriptive test names
- Group related tests in classes

Example test structure:

```python
class TestNewFeature:
    def test_basic_functionality(self):
        """Test the basic use case."""
        result = my_function("input")
        assert result == "expected"

    def test_edge_case_empty_string(self):
        """Test handling of empty strings."""
        result = my_function("")
        assert result == ""

    def test_error_on_invalid_input(self):
        """Test that invalid input raises appropriate error."""
        with pytest.raises(ValueError):
            my_function(None)
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=caseshift --cov-report=html

# Run specific test file
pytest tests/test_converter.py

# Run specific test
pytest tests/test_converter.py::TestSplitWords::test_basic

# Run with verbose output
pytest -v
```

### Code Coverage

Aim for at least 90% code coverage for new features:

```bash
# Generate coverage report
pytest --cov=caseshift --cov-report=term-missing

# Generate HTML report
pytest --cov=caseshift --cov-report=html
# Open htmlcov/index.html in browser
```

## Pull Request Process

### Before Submitting

1. **Update your fork** with the latest upstream changes:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Run the test suite**:
   ```bash
   pytest
   ```

3. **Check code formatting**:
   ```bash
   black --check src/ tests/
   ```

4. **Run type checking** (if applicable):
   ```bash
   mypy src/
   ```

5. **Update documentation** if needed

### Creating the Pull Request

1. Push your changes to your fork:
   ```bash
   git push origin your-branch-name
   ```

2. Go to GitHub and create a pull request

3. Fill out the PR template with:
   - Clear description of changes
   - Motivation for the changes
   - Any breaking changes
   - Screenshots (if UI changes)
   - Related issues (use "Fixes #123" or "Closes #123")

### PR Title Format

Use conventional commit format:

- `feat: Add new case conversion style`
- `fix: Handle empty string edge case`
- `docs: Update installation instructions`
- `test: Add tests for acronym handling`
- `refactor: Simplify split_words function`
- `chore: Update dependencies`

### After Submitting

- Respond to review comments promptly
- Make requested changes in new commits
- Keep the PR up to date with the main branch
- Be patient - reviews may take a few days

## Development Workflow

### Branch Naming

- `feature/description` - New features
- `fix/description` - Bug fixes
- `docs/description` - Documentation updates
- `test/description` - Test improvements
- `refactor/description` - Code refactoring

### Commit Messages

Write clear, descriptive commit messages:

```
Add Title Case conversion feature

- Implement to_title_case() function
- Update CLI to support 'title' option
- Add tests for Title Case conversion
- Update documentation with examples
```

### Staying Updated

Keep your fork synchronized:

```bash
# Fetch upstream changes
git fetch upstream

# Merge upstream changes into your branch
git merge upstream/main

# Or rebase your changes onto upstream
git rebase upstream/main
```

## Getting Help

If you need help:

1. Check the existing documentation
2. Search existing issues and pull requests
3. Create a new issue with your question
4. Tag it as "question"

## Recognition

Contributors will be:
- Listed in the project's contributors
- Mentioned in release notes (for significant contributions)
- Appreciated in the community!

Thank you for contributing to caseshift!
