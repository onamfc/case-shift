#!/bin/bash
# Example pre-commit hook for enforcing naming conventions
# Place this in .git/hooks/pre-commit and make it executable

echo "Checking naming conventions..."

# Configuration
EXPECTED_CASE="snake"  # Change to your preferred case style

# Get list of staged files
STAGED_FILES=$(git diff --cached --name-only --diff-filter=ACM | grep -E '\.(py|js|ts)$')

if [ -z "$STAGED_FILES" ]; then
    echo "No relevant files to check."
    exit 0
fi

# Flag for tracking violations
VIOLATIONS=0

# Check each file
for FILE in $STAGED_FILES; do
    # Extract variable names (basic pattern, adjust for your language)
    # Python example: look for variable assignments
    VARIABLES=$(git diff --cached $FILE | grep -E '^\+' | grep -oP '\b[a-z_][a-z0-9_]*\s*=' | sed 's/\s*=//')

    if [ -z "$VARIABLES" ]; then
        continue
    fi

    echo "Checking $FILE..."

    # Check each variable
    while IFS= read -r VAR; do
        # Detect the case style
        DETECTED=$(echo "$VAR" | caseshift --detect --to snake 2>&1 | grep "Detected:" | awk '{print $2}')

        if [ "$DETECTED" != "$EXPECTED_CASE" ] && [ "$DETECTED" != "unknown" ]; then
            echo "  Warning: $VAR is in $DETECTED case, expected $EXPECTED_CASE"
            VIOLATIONS=$((VIOLATIONS + 1))
        fi
    done <<< "$VARIABLES"
done

if [ $VIOLATIONS -gt 0 ]; then
    echo
    echo "Found $VIOLATIONS naming convention violations."
    echo "Please convert variables to $EXPECTED_CASE case."
    echo
    echo "Tip: Use caseshift to convert:"
    echo "  echo 'variableName' | caseshift --to $EXPECTED_CASE"
    exit 1
fi

echo "Naming conventions check passed!"
exit 0
