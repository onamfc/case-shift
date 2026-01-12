# Changelog

All notable changes to caseshift will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

#### Major Features
- Interactive mode with `--interactive` flag for user-friendly conversion
- Three new case styles:
  - Title_Case (capitalized words with underscores)
  - Train-Case (capitalized words with hyphens)
  - UPPER-KEBAB-CASE (uppercase words with hyphens)
- Enhanced error messages with available case styles listed
- Version flag now shows actual package version

#### Development Tools
- **Makefile** with professional development workflow
  - `make test` - Run tests
  - `make test-cov` - Run tests with coverage
  - `make format` - Format code with black
  - `make lint` - Run flake8 linter
  - `make type-check` - Run mypy type checker
  - `make all` - Run all quality checks
  - `make demo` - Quick demo of caseshift
  - `make clean` - Remove build artifacts
  - `make run-examples` - Run all examples

#### Examples & Integration
- **File conversion example** (`examples/file_conversion_example.py`)
  - Convert all variables in Python source files
  - Dry-run mode for safe preview
  - Automatic backup creation
  - Production-ready automation
- **Bulk file renaming example** (`examples/rename_project_files.sh`)
  - Rename multiple files with pattern matching
  - Git integration (git mv)
  - Dry-run mode
  - Ready-to-use templates
- **VS Code integration guide** (`examples/vscode_integration.md`)
  - 7 different integration methods
  - Tasks configuration (recommended)
  - Keybindings and snippets
  - Shell aliases and scripts
- Enhanced `examples/README.md` with:
  - Detailed descriptions of all 7 examples
  - Usage tips for different skill levels
  - Common use cases table
  - Troubleshooting guide

#### Documentation
- Comprehensive documentation including:
  - Complete README with usage examples (no emoji icons, clean professional style)
  - CONTRIBUTING.md with development guidelines
  - QUICKSTART.md for rapid onboarding
  - NEW_ADDITIONS_SUMMARY.md documenting latest features
  - RENAMING_SUMMARY.md for project rename details
  - IMPROVEMENTS_SUMMARY.md for all enhancements
- Package configuration files:
  - pyproject.toml for modern Python packaging
  - setup.py for backward compatibility
  - requirements.txt and requirements-dev.txt
- GitHub templates:
  - Issue templates (bug report, feature request)
  - Pull request template
- Enhanced test coverage for edge cases and new features
- Improved docstrings with examples for all public functions

### Changed
- Project renamed from "var-case" to "caseshift"
- CLI command changed from `var-case` to `caseshift`
- Python package renamed from `var_case` to `caseshift`
- CLI now requires `--to` option explicitly (or use `--interactive`)
- Error messages are more descriptive and helpful
- Better detection logic for Title Case, Train Case, and Upper Kebab Case
- README now uses clean professional style without emoji icons
- GitHub username updated to "onamfc" throughout project

### Fixed
- Package can now be properly installed with pip
- Dependencies are correctly specified
- CLI entry point properly configured
- All imports updated for new package name
- Test suite updated with new package references

## [0.1.0] - 2025-01-11

### Added

#### Initial Release
- Core conversion functions for 6 case styles:
  - camelCase
  - PascalCase
  - snake_case
  - kebab-case
  - SCREAMING_SNAKE_CASE
  - dot.case
- Auto-detection of input case style
- Batch processing mode with `--batch` flag
- Quiet mode with `--quiet` flag for scripting
- Detect mode with `--detect` flag
- Colorized output for better readability
- Pipeline-friendly stdin/stdout interface
- Intelligent acronym handling (e.g., HTTPSConnection → https_connection)
- Click-based CLI with proper error handling
- Comprehensive test suite with pytest
- MIT License
- Basic README with project description

#### Core API Functions
- `to_camel_case()` - Convert to camelCase
- `to_pascal_case()` - Convert to PascalCase
- `to_snake_case()` - Convert to snake_case
- `to_kebab_case()` - Convert to kebab-case
- `to_screaming_snake_case()` - Convert to SCREAMING_SNAKE_CASE
- `to_dot_case()` - Convert to dot.case
- `to_title_case()` - Convert to Title_Case
- `to_train_case()` - Convert to Train-Case
- `to_upper_kebab_case()` - Convert to UPPER-KEBAB-CASE
- `detect_case()` - Auto-detect case style
- `convert_case()` - Generic converter function
- `split_words()` - Intelligent word splitting

#### Examples Included
- `api_usage.py` - 10 Python API usage examples
- `batch_conversion.sh` - Batch CLI examples
- `git_hook.sh` - Pre-commit hook template
- `refactoring_workflow.sh` - Cross-language workflows

---

## Version History Summary

- **v0.1.0** (2025-01-11) - Initial release with 9 case styles
- **Unreleased** - Major enhancements: Makefile, advanced examples, VS Code integration

---

## Migration Notes

### Upgrading from var-case to caseshift

If you were using the early "var-case" version:

**CLI Command:**
```bash
# Old
var-case myVariable --to snake

# New
caseshift myVariable --to snake
```

**Python Import:**
```python
# Old
from var_case import to_snake_case

# New
from caseshift import to_snake_case
```

**Installation:**
```bash
# Uninstall old (if installed)
pip uninstall var-case

# Install new
pip install -e .
```

---

[Unreleased]: https://github.com/onamfc/caseshift/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/onamfc/caseshift/releases/tag/v0.1.0
