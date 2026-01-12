# caseshift Examples

This directory contains practical examples of using caseshift in real-world scenarios.

## 📚 Contents

### Basic Examples
- **`api_usage.py`** - Using caseshift as a Python library (10 examples)
- **`batch_conversion.sh`** - Batch converting variable names from files
- **`refactoring_workflow.sh`** - Common refactoring workflows across languages

### Advanced Examples
- **`file_conversion_example.py`** - Convert all variables in a Python file ⭐ NEW
- **`rename_project_files.sh`** - Bulk rename project files with pattern matching ⭐ NEW
- **`git_hook.sh`** - Pre-commit hook for enforcing naming conventions

### Integration Examples
- **`vscode_integration.md`** - VS Code integration guide (7 methods) ⭐ NEW

## 🚀 Quick Start

Install caseshift first:
```bash
pip install -e .
```

Run examples:
```bash
# Python library examples
python examples/api_usage.py

# File conversion (creates demo file)
python examples/file_conversion_example.py

# Batch conversion
bash examples/batch_conversion.sh

# Bulk file renaming
bash examples/rename_project_files.sh

# Refactoring workflows
bash examples/refactoring_workflow.sh
```

## 📖 Example Descriptions

### 1. API Usage (`api_usage.py`)
**What it does:** Comprehensive Python API examples

**Demonstrates:**
- Basic conversion between all case styles
- Auto-detection of case styles
- Batch processing multiple variables
- API response conversion (JSON keys)
- Database column to code variable conversion
- Acronym handling
- Error handling

**Run:** `python examples/api_usage.py`

---

### 2. File Conversion (`file_conversion_example.py`) ⭐
**What it does:** Convert all variables in a Python source file

**Demonstrates:**
- Extract variables from Python code
- Convert variables in place
- Dry-run mode (preview changes)
- Automatic backup creation
- Production-ready file processing

**Run:** `python examples/file_conversion_example.py`

**Key Features:**
- ✅ Automatic backup (.py.backup)
- ✅ Dry-run mode (safe preview)
- ✅ Regex-based variable extraction
- ✅ Preserves code structure

**Example Output:**
```
Converting variables in: /tmp/sample.py
Target case: snake_case

Found 12 unique variables:

  userName                       (camel) → user_name
  emailAddress                   (camel) → email_address
  isActive                       (camel) → is_active
  ...

Summary: 12 variables would be changed
```

---

### 3. Bulk File Renaming (`rename_project_files.sh`) ⭐
**What it does:** Rename multiple files in a project

**Demonstrates:**
- Bulk rename with pattern matching
- Different strategies (by extension, by pattern)
- Git integration (git mv)
- Dry-run mode
- Real-world templates

**Run:** `bash examples/rename_project_files.sh`

**Examples shown:**
- Convert React components: `NavBar.jsx` → `nav-bar.jsx`
- Convert Python modules: `UserModel.py` → `user_model.py`
- Convert JS controllers: `userController.js` → `user-controller.js`
- Selective renaming with patterns

---

### 4. VS Code Integration (`vscode_integration.md`) ⭐
**What it does:** Complete guide for VS Code integration

**7 Integration Methods:**
1. Custom keybindings
2. Tasks configuration (recommended)
3. User snippets
4. External terminal script
5. Quick commands
6. Shell aliases
7. Code action provider (extension)

**Best for:** Developers who use VS Code daily

---

### 5. Batch Conversion (`batch_conversion.sh`)
**What it does:** Command-line batch processing examples

**Demonstrates:**
- Process lists of variables
- Heredoc usage
- Piping from files
- Quiet mode for scripts
- Save to file

---

### 6. Refactoring Workflows (`refactoring_workflow.sh`)
**What it does:** Real-world refactoring scenarios

**Demonstrates:**
- JavaScript → Python conversion
- Python → JavaScript conversion
- SQL column name generation
- CSS classes → JS constants
- Mixed style detection and conversion
- Class names → file names

---

### 7. Git Hook (`git_hook.sh`)
**What it does:** Pre-commit hook for naming convention enforcement

**Demonstrates:**
- Automatic code checking
- Block commits with violations
- Helpful error messages
- Integration with git workflow

**Setup:**
```bash
cp examples/git_hook.sh .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## 💡 Usage Tips

### For Beginners
1. Start with `api_usage.py` - see all features
2. Try `batch_conversion.sh` - learn CLI usage
3. Check `vscode_integration.md` - daily workflow

### For Advanced Users
1. Use `file_conversion_example.py` - automate conversions
2. Use `rename_project_files.sh` - bulk renaming
3. Set up `git_hook.sh` - enforce standards

### For Team Leads
1. Share `refactoring_workflow.sh` - standardize conversions
2. Set up `git_hook.sh` - enforce team conventions
3. Customize examples for your project

## 🎯 Common Use Cases

| Use Case | Example to Use |
|----------|----------------|
| Convert Python variables | `file_conversion_example.py` |
| Rename project files | `rename_project_files.sh` |
| Learn the API | `api_usage.py` |
| Refactor between languages | `refactoring_workflow.sh` |
| VS Code integration | `vscode_integration.md` |
| Enforce naming standards | `git_hook.sh` |

## 🔧 Customization

All examples can be customized:

- **Change target case:** Modify `--to snake` to any case style
- **Add patterns:** Extend regex patterns for your needs
- **Integrate tools:** Combine with grep, sed, awk, etc.
- **Create workflows:** Chain examples together

## 📝 Contributing Examples

Have a great example? Share it!

1. Create your example file
2. Add description here
3. Submit a PR

## 🆘 Troubleshooting

**Example not running?**
- Check caseshift is installed: `caseshift --version`
- Ensure examples are executable: `chmod +x examples/*.sh`
- Check file paths in examples

**Need help?**
- Open an issue on GitHub
- Check main README.md
- Read CONTRIBUTING.md
