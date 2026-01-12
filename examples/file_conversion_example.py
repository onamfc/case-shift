#!/usr/bin/env python3
"""
Example: Convert all variable names in a Python file.

This example shows how to use caseshift to programmatically convert
all variable names in a Python source file from one case style to another.
"""

import re
from pathlib import Path
from caseshift import convert_case, detect_case


def extract_variables_from_python(content: str) -> list[str]:
    """
    Extract variable names from Python code.

    This is a simplified example - in production you'd want to use
    ast (Abstract Syntax Tree) for more accurate parsing.
    """
    # Pattern to match variable assignments
    pattern = r'\b([a-z_][a-z0-9_]*)\s*='
    variables = re.findall(pattern, content, re.IGNORECASE)

    # Filter out keywords and common built-ins
    keywords = {'if', 'for', 'while', 'def', 'class', 'import', 'from', 'return', 'None', 'True', 'False'}
    return [v for v in set(variables) if v not in keywords and not v.startswith('_')]


def convert_file_variables(file_path: str, target_case: str, dry_run: bool = True):
    """
    Convert all variables in a Python file to target case style.

    Args:
        file_path: Path to the Python file
        target_case: Target case style (snake, camel, pascal, etc.)
        dry_run: If True, only show what would be changed without modifying file
    """
    print(f"\n{'='*70}")
    print(f"Converting variables in: {file_path}")
    print(f"Target case: {target_case}")
    print(f"Mode: {'DRY RUN (no changes)' if dry_run else 'LIVE (will modify file)'}")
    print(f"{'='*70}\n")

    # Read the file
    path = Path(file_path)
    if not path.exists():
        print(f"❌ Error: File not found: {file_path}")
        return

    content = path.read_text()

    # Extract variables
    variables = extract_variables_from_python(content)

    if not variables:
        print("No variables found in file.")
        return

    print(f"Found {len(variables)} unique variables:\n")

    # Track changes
    changes = {}
    new_content = content

    for var in sorted(variables):
        detected = detect_case(var)
        converted = convert_case(var, target_case)

        if var != converted:
            changes[var] = converted
            print(f"  {var:30} ({detected:15}) → {converted}")

            # Replace in content (word boundaries to avoid partial matches)
            new_content = re.sub(r'\b' + re.escape(var) + r'\b', converted, new_content)
        else:
            print(f"  {var:30} ({detected:15}) → (no change)")

    # Summary
    print(f"\n{'='*70}")
    print(f"Summary: {len(changes)} variables would be changed")
    print(f"{'='*70}\n")

    if changes and not dry_run:
        # Backup original file
        backup_path = path.with_suffix('.py.backup')
        backup_path.write_text(content)
        print(f"✅ Backup created: {backup_path}")

        # Write new content
        path.write_text(new_content)
        print(f"✅ File updated: {file_path}")
        print(f"\nTo restore: mv {backup_path} {file_path}")
    elif changes:
        print("ℹ️  This was a dry run. No files were modified.")
        print(f"   Run with dry_run=False to apply changes.")


def demo_with_sample_file():
    """Create a sample file and demonstrate conversion."""
    # Create sample Python file
    sample_code = '''#!/usr/bin/env python3
"""Sample Python file with mixed naming conventions."""

class UserManager:
    def __init__(self):
        self.userName = None
        self.emailAddress = None
        self.isActive = True
        self.createdAt = None

    def getUserInfo(self):
        """Get user information."""
        firstName = self.userName.split()[0]
        lastName = self.userName.split()[1]
        fullName = f"{firstName} {lastName}"
        return fullName

    def validateEmail(self, emailAddr):
        """Validate email address."""
        atSymbol = "@" in emailAddr
        dotSymbol = "." in emailAddr
        return atSymbol and dotSymbol

# Usage
userMgr = UserManager()
userMgr.userName = "John Doe"
userMgr.emailAddress = "john@example.com"
currentStatus = userMgr.isActive
'''

    # Write sample file
    sample_path = Path('/tmp/sample_caseshift_demo.py')
    sample_path.write_text(sample_code)
    print(f"✅ Created sample file: {sample_path}")

    # Demonstrate conversion
    print("\n" + "="*70)
    print("DEMO: Converting camelCase variables to snake_case")
    print("="*70)

    convert_file_variables(str(sample_path), 'snake', dry_run=True)

    print("\n" + "="*70)
    print("Want to see more? Try these:")
    print("="*70)
    print(f"1. View the sample file: cat {sample_path}")
    print(f"2. Convert to kebab-case: convert_file_variables('{sample_path}', 'kebab')")
    print(f"3. Actually apply changes: convert_file_variables('{sample_path}', 'snake', dry_run=False)")
    print("\n")


if __name__ == "__main__":
    print("\n🔧 CaseShift File Conversion Example\n")

    # Run the demo
    demo_with_sample_file()

    print("\n" + "="*70)
    print("💡 Usage Tips:")
    print("="*70)
    print("""
1. Always use dry_run=True first to preview changes
2. The function creates .backup files automatically
3. For production use, consider using AST parsing for accuracy
4. Test on a copy of your file first!

Example usage:
    from file_conversion_example import convert_file_variables

    # Preview changes
    convert_file_variables('my_file.py', 'snake', dry_run=True)

    # Apply changes
    convert_file_variables('my_file.py', 'snake', dry_run=False)
""")
