# VS Code Integration for CaseShift

This guide shows how to integrate CaseShift with Visual Studio Code for quick variable name conversion.

## Method 1: Custom Keybindings (Recommended)

Add these to your VS Code keybindings (`Cmd+K Cmd+S` or `Ctrl+K Ctrl+S`):

### keybindings.json

```json
[
  {
    "key": "ctrl+shift+s",
    "command": "editor.action.insertSnippet",
    "when": "editorTextFocus",
    "args": {
      "name": "Convert to snake_case"
    }
  },
  {
    "key": "ctrl+shift+c",
    "command": "editor.action.insertSnippet",
    "when": "editorTextFocus",
    "args": {
      "name": "Convert to camelCase"
    }
  },
  {
    "key": "ctrl+shift+k",
    "command": "editor.action.insertSnippet",
    "when": "editorTextFocus",
    "args": {
      "name": "Convert to kebab-case"
    }
  }
]
```

## Method 2: Tasks Configuration

Create `.vscode/tasks.json` in your project:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Convert to snake_case",
      "type": "shell",
      "command": "echo '${selectedText}' | caseshift --to snake --quiet",
      "presentation": {
        "reveal": "always",
        "panel": "dedicated"
      }
    },
    {
      "label": "Convert to camelCase",
      "type": "shell",
      "command": "echo '${selectedText}' | caseshift --to camel --quiet",
      "presentation": {
        "reveal": "always",
        "panel": "dedicated"
      }
    },
    {
      "label": "Convert to kebab-case",
      "type": "shell",
      "command": "echo '${selectedText}' | caseshift --to kebab --quiet",
      "presentation": {
        "reveal": "always",
        "panel": "dedicated"
      }
    },
    {
      "label": "Detect case style",
      "type": "shell",
      "command": "echo '${selectedText}' | caseshift --to snake --detect",
      "presentation": {
        "reveal": "always",
        "panel": "dedicated"
      }
    }
  ]
}
```

**Usage:** Select text → `Cmd+Shift+P` (or `Ctrl+Shift+P`) → Type "Run Task" → Choose conversion

## Method 3: User Snippets

Add to your user snippets (File → Preferences → User Snippets):

### For Python (`python.json`):

```json
{
  "Convert to snake_case": {
    "prefix": "tosnake",
    "body": [
      "${TM_SELECTED_TEXT/(.)([A-Z])/\\1_\\2/g}"
    ],
    "description": "Convert selected text to snake_case"
  }
}
```

## Method 4: External Terminal Script

Create a script in your project:

### `.vscode/scripts/convert.sh`

```bash
#!/bin/bash
# Convert clipboard content and copy result back

# Get clipboard content
if command -v pbpaste &> /dev/null; then
    # macOS
    text=$(pbpaste)
elif command -v xclip &> /dev/null; then
    # Linux
    text=$(xclip -o)
else
    echo "Clipboard not supported"
    exit 1
fi

# Convert
result=$(echo "$text" | caseshift --to "$1" --quiet)

# Copy back to clipboard
if command -v pbcopy &> /dev/null; then
    # macOS
    echo "$result" | pbcopy
elif command -v xclip &> /dev/null; then
    # Linux
    echo "$result" | xclip -selection clipboard
fi

echo "Converted to $1: $result"
```

Make it executable:
```bash
chmod +x .vscode/scripts/convert.sh
```

Add task in `.vscode/tasks.json`:

```json
{
  "label": "Convert Clipboard to snake_case",
  "type": "shell",
  "command": "${workspaceFolder}/.vscode/scripts/convert.sh snake"
}
```

## Method 5: Quick Commands (settings.json)

Add to your `settings.json`:

```json
{
  "terminal.integrated.env.osx": {
    "CS_SNAKE": "caseshift --to snake --quiet",
    "CS_CAMEL": "caseshift --to camel --quiet",
    "CS_KEBAB": "caseshift --to kebab --quiet"
  },
  "terminal.integrated.env.linux": {
    "CS_SNAKE": "caseshift --to snake --quiet",
    "CS_CAMEL": "caseshift --to camel --quiet",
    "CS_KEBAB": "caseshift --to kebab --quiet"
  }
}
```

Usage in terminal:
```bash
echo "myVariable" | caseshift --to snake
```

## Method 6: Shell Aliases (Outside VS Code)

Add to your `~/.bashrc` or `~/.zshrc`:

```bash
# CaseShift aliases
alias cs-snake='caseshift --to snake --quiet'
alias cs-camel='caseshift --to camel --quiet'
alias cs-kebab='caseshift --to kebab --quiet'
alias cs-pascal='caseshift --to pascal --quiet'
alias cs-detect='caseshift --detect --to snake'

# Function for interactive conversion
csconv() {
    local text="${1:-$(pbpaste)}"
    local target="${2:-snake}"
    echo "$text" | caseshift --to "$target" --quiet | tee >(pbcopy)
}
```

Usage:
```bash
# Convert from clipboard
csconv myVariable snake

# Pipe from command
echo "myVariable" | cs-snake

# Detect case
echo "myVariable" | cs-detect
```

## Method 7: Code Action Provider (Advanced)

For a full extension, create a VS Code extension:

### `extension.js` (simplified)

```javascript
const vscode = require('vscode');
const { exec } = require('child_process');

function activate(context) {
    // Register command
    let disposable = vscode.commands.registerCommand(
        'caseshift.convertToSnake',
        async () => {
            const editor = vscode.window.activeTextEditor;
            if (!editor) return;

            const selection = editor.selection;
            const text = editor.document.getText(selection);

            exec(`echo "${text}" | caseshift --to snake --quiet`, (error, stdout) => {
                if (!error) {
                    editor.edit(editBuilder => {
                        editBuilder.replace(selection, stdout.trim());
                    });
                }
            });
        }
    );

    context.subscriptions.push(disposable);
}

exports.activate = activate;
```

## Recommended Setup

For most users, I recommend **Method 2 (Tasks)** because:
- ✅ Easy to set up
- ✅ Works across all file types
- ✅ No additional dependencies
- ✅ Can be project-specific

### Quick Setup:

1. Create `.vscode/tasks.json` in your project (see Method 2)
2. Select any variable name
3. Press `Cmd+Shift+P` (or `Ctrl+Shift+P`)
4. Type "Run Task"
5. Choose your conversion

## Tips

- **Tip 1:** Bind frequently-used conversions to keyboard shortcuts
- **Tip 2:** Use tasks for project-specific naming conventions
- **Tip 3:** Combine with multi-cursor editing for bulk conversions
- **Tip 4:** Create workspace-specific tasks for consistency

## Example Workflow

```
1. Select variable name: "myVariableName"
2. Press Cmd+Shift+P
3. Type "Run Task" → "Convert to snake_case"
4. Result: "my_variable_name"
```

## Troubleshooting

**Q: Command not found**
- Ensure caseshift is installed: `pip install -e .`
- Check it's in PATH: `which caseshift`

**Q: Tasks not showing**
- Reload VS Code: `Cmd+Shift+P` → "Reload Window"
- Check tasks.json syntax is valid JSON

**Q: Selected text not converting**
- Make sure text is actually selected
- Try running command manually in terminal first

## Want More?

Check out these related extensions:
- **Change Case** extension (uses caseshift under the hood)
- **Multi-cursor** for bulk editing
- **Regex Find/Replace** for pattern-based conversion

---

**Have a better integration method?** Share it on GitHub!
