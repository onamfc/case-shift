# Changelog

All notable changes to caseshift will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Interactive mode with `--interactive` flag for user-friendly conversion
- Three new case styles:
  - Title_Case (capitalized words with underscores)
  - Train-Case (capitalized words with hyphens)
  - UPPER-KEBAB-CASE (uppercase words with hyphens)
- Enhanced error messages with available case styles listed
- Version flag now shows actual package version
- Comprehensive documentation including:
  - Complete README with usage examples
  - CONTRIBUTING.md with development guidelines
  - This CHANGELOG.md for tracking changes
- Examples directory with real-world use cases
- Package configuration files:
  - pyproject.toml for modern Python packaging
  - setup.py for backward compatibility
  - requirements.txt and requirements-dev.txt
- Enhanced test coverage for edge cases and new features
- Improved docstrings with examples for all public functions

### Changed
- CLI now requires `--to` option explicitly (or use `--interactive`)
- Error messages are more descriptive and helpful
- Better detection logic for Title Case, Train Case, and Upper Kebab Case

### Fixed
- Package can now be properly installed with pip
- Dependencies are correctly specified
- CLI entry point properly configured

## [0.1.0] - 2025-01-11

### Added
- Initial release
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

### Core Features
- `to_camel_case()` - Convert to camelCase
- `to_pascal_case()` - Convert to PascalCase
- `to_snake_case()` - Convert to snake_case
- `to_kebab_case()` - Convert to kebab-case
- `to_screaming_snake_case()` - Convert to SCREAMING_SNAKE_CASE
- `to_dot_case()` - Convert to dot.case
- `detect_case()` - Auto-detect case style
- `convert_case()` - Generic converter function
- `split_words()` - Intelligent word splitting

[Unreleased]: https://github.com/onamfc/caseshift/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/onamfc/caseshift/releases/tag/v0.1.0
