#!/bin/bash
# Examples of batch processing with caseshift

echo "=== Batch Conversion Examples ==="
echo

# Example 1: Convert a list of variables
echo "Example 1: Converting a list of camelCase variables to snake_case"
echo "Input variables:"
cat << EOF | tee /tmp/variables.txt
firstName
lastName
emailAddress
phoneNumber
dateOfBirth
EOF

echo
echo "Converted to snake_case:"
cat /tmp/variables.txt | caseshift --to snake --batch
echo

# Example 2: Using heredoc
echo "Example 2: Using heredoc for inline conversion"
cat << EOF | caseshift --to kebab --batch
myFirstVariable
mySecondVariable
myThirdVariable
EOF
echo

# Example 3: Quiet mode for scripting
echo "Example 3: Quiet mode (no colors, for scripting)"
echo "myVariable" | caseshift --to snake --quiet
echo

# Example 4: Extract and convert from a file
echo "Example 4: Extract variables from a sample file"
# Create a sample file
cat << 'EOF' > /tmp/sample_code.txt
myVariable = 10
anotherVariable = 20
thirdVariable = 30
EOF

echo "Original file:"
cat /tmp/sample_code.txt
echo

echo "Extracted and converted to kebab-case:"
grep -oP '\b[a-z][a-zA-Z0-9]*(?=\s*=)' /tmp/sample_code.txt | caseshift --to kebab --batch
echo

# Example 5: Convert and save to file
echo "Example 5: Convert and save to file"
echo -e "myVariable\nanotherVariable" | caseshift --to snake --batch --quiet > /tmp/converted.txt
echo "Saved to /tmp/converted.txt:"
cat /tmp/converted.txt
echo

# Cleanup
rm -f /tmp/variables.txt /tmp/sample_code.txt /tmp/converted.txt

echo "=== All batch examples completed ==="
