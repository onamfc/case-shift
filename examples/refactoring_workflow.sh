#!/bin/bash
# Common refactoring workflows using caseshift

echo "=== Refactoring Workflow Examples ==="
echo

# Example 1: Convert JavaScript to Python style
echo "Example 1: Converting JavaScript variables to Python style"
cat << 'EOF' > /tmp/javascript_vars.txt
firstName
lastName
emailAddress
isActive
hasPermission
EOF

echo "JavaScript variables (camelCase):"
cat /tmp/javascript_vars.txt
echo

echo "Converted to Python style (snake_case):"
cat /tmp/javascript_vars.txt | caseshift --to snake --batch
echo

# Example 2: Generate SQL column names from code variables
echo "Example 2: Code variables to SQL column names"
cat << 'EOF' | caseshift --to snake --batch --quiet
userId
createdAt
updatedAt
isDeleted
emailVerified
EOF
echo

# Example 3: Convert Python to JavaScript
echo "Example 3: Python variables to JavaScript style"
cat << 'EOF' > /tmp/python_vars.txt
user_id
created_at
updated_at
is_active
email_address
EOF

echo "Python variables (snake_case):"
cat /tmp/python_vars.txt
echo

echo "Converted to JavaScript style (camelCase):"
cat /tmp/python_vars.txt | caseshift --to camel --batch
echo

# Example 4: Generate constants
echo "Example 4: Generate constants from regular variables"
echo -e "apiKey\ndatabaseUrl\nmaxRetries" | caseshift --to screaming --batch
echo

# Example 5: CSS class names to JavaScript
echo "Example 5: CSS classes to JavaScript constants"
cat << 'EOF' | caseshift --to camel --batch
nav-item
menu-button
user-profile
sidebar-container
EOF
echo

# Example 6: Detect and convert mixed styles
echo "Example 6: Detect and convert mixed naming styles"
cat << 'EOF' > /tmp/mixed_vars.txt
myVariable
another_variable
SomeClass
yet-another-var
MY_CONSTANT
EOF

echo "Mixed styles:"
cat /tmp/mixed_vars.txt
echo

echo "Detecting case styles:"
while IFS= read -r var; do
    detected=$(echo "$var" | caseshift --to snake --detect 2>&1 | grep "Detected:" | awk '{print $2}')
    printf "%-25s -> %s\n" "$var" "$detected"
done < /tmp/mixed_vars.txt
echo

echo "Converting all to snake_case:"
cat /tmp/mixed_vars.txt | caseshift --to snake --batch
echo

# Example 7: Generate file names from class names
echo "Example 7: Class names to file names (kebab-case)"
cat << 'EOF' | caseshift --to kebab --batch --quiet | sed 's/$/.js/'
UserController
AuthenticationService
DatabaseConnection
PaymentProcessor
EOF
echo

# Cleanup
rm -f /tmp/javascript_vars.txt /tmp/python_vars.txt /tmp/mixed_vars.txt

echo "=== All refactoring examples completed ==="
