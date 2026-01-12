# Quick Start Guide

Get up and running with caseshift in 2 minutes!

## Installation

```bash
# 1. Navigate to project directory
cd /Users/brandon/PycharmProjects/caseshift-main

# 2. Install dependencies
pip install -r requirements.txt

# 3. Install caseshift (editable mode)
pip install -e .

# 4. Verify installation
caseshift --version
```

## First Commands

```bash
# Convert to snake_case
caseshift myVariable --to snake
# Output: myVariable -> my_variable

# Convert to kebab-case
caseshift HelloWorld --to kebab
# Output: HelloWorld -> hello-world

# Auto-detect current case
caseshift HTTPSConnection --to snake --detect
# Output: Detected: pascal
#         HTTPSConnection -> https_connection

# Try interactive mode
caseshift --interactive
```

## Common Use Cases

### 1. Single Conversion
```bash
caseshift myVariable --to snake
```

### 2. Batch Processing
```bash
cat << EOF | caseshift --to kebab --batch
firstName
lastName
emailAddress
EOF
```

### 3. Piping from Command
```bash
echo "myVariable" | caseshift --to snake --quiet
```

### 4. Python API
```python
from caseshift import to_snake_case, detect_case

print(to_snake_case("myVariable"))  # my_variable
print(detect_case("HelloWorld"))     # pascal
```

## All Available Case Styles

| Command Flag | Example Output | Description |
|-------------|----------------|-------------|
| `--to camel` | `myVariable` | camelCase |
| `--to pascal` | `MyVariable` | PascalCase |
| `--to snake` | `my_variable` | snake_case |
| `--to kebab` | `my-variable` | kebab-case |
| `--to screaming` | `MY_VARIABLE` | SCREAMING_SNAKE_CASE |
| `--to dot` | `my.variable` | dot.case |
| `--to title` | `My_Variable` | Title_Case |
| `--to train` | `My-Variable` | Train-Case |
| `--to upper-kebab` | `MY-VARIABLE` | UPPER-KEBAB-CASE |

## Running Tests

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run all tests
pytest

# Run with coverage
pytest --cov=caseshift --cov-report=html

# Run specific test file
pytest tests/test_converter.py
```

## Examples

Explore real-world examples:
```bash
# Python API examples
python examples/api_usage.py

# Shell scripting examples
bash examples/batch_conversion.sh
bash examples/refactoring_workflow.sh
```

## Help & Documentation

```bash
# CLI help
caseshift --help

# Read full documentation
cat README.md

# Contributing guidelines
cat CONTRIBUTING.md
```

## Next Steps

1. ✅ Read the full [README.md](README.md)
2. ✅ Try the [examples](examples/)
3. ✅ Check the [CHANGELOG.md](CHANGELOG.md)
4. ✅ Read [CONTRIBUTING.md](CONTRIBUTING.md) if you want to contribute

Happy converting! 🚀
