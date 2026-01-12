#!/bin/bash
# Example: Bulk rename project files using caseshift
# Demonstrates converting file names from one case style to another

echo "=== CaseShift: Bulk File Renaming Example ==="
echo ""

# Create a temporary demo directory
DEMO_DIR="/tmp/caseshift_rename_demo"
rm -rf "$DEMO_DIR"
mkdir -p "$DEMO_DIR"
cd "$DEMO_DIR"

echo "📁 Setting up demo project in: $DEMO_DIR"
echo ""

# Create sample files with different naming conventions
echo "Creating sample files with mixed naming conventions..."
touch userController.js
touch productService.js
touch databaseConnection.js
touch authenticationHelper.js
touch paymentProcessor.js
touch emailValidator.js
touch UserModel.py
touch ProductModel.py
touch DatabaseHelper.py

echo "✅ Created sample files"
echo ""

# Function to rename files
rename_files() {
    local pattern=$1
    local target_case=$2
    local extension=$3

    echo "=== Converting $extension files to $target_case ===="
    echo ""

    # Find files matching pattern
    for file in *.$extension; do
        if [ -f "$file" ]; then
            # Extract filename without extension
            filename="${file%.*}"

            # Convert using caseshift
            new_name=$(echo "$filename" | caseshift --to "$target_case" --quiet)
            new_file="${new_name}.${extension}"

            if [ "$file" != "$new_file" ]; then
                echo "  $file → $new_file"
                # Uncomment to actually rename:
                # mv "$file" "$new_file"
            else
                echo "  $file (no change needed)"
            fi
        fi
    done
    echo ""
}

# Show current files
echo "📋 Current files:"
ls -1
echo ""

# Example 1: Convert JavaScript files from camelCase to kebab-case
echo "Example 1: JavaScript files (camelCase → kebab-case)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
rename_files "*" "kebab" "js"

# Example 2: Convert Python files from PascalCase to snake_case
echo "Example 2: Python files (PascalCase → snake_case)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
rename_files "*" "snake" "py"

# More advanced example: Rename with different patterns
echo "=== Advanced Example: Batch Rename with Prefixes ==="
echo ""

# Create some test files
mkdir -p "$DEMO_DIR/components"
cd "$DEMO_DIR/components"
touch NavBar.jsx
touch SideBar.jsx
touch FooterComponent.jsx
touch HeaderComponent.jsx

echo "📋 Component files:"
ls -1
echo ""

echo "Converting React components to kebab-case..."
for file in *.jsx; do
    if [ -f "$file" ]; then
        filename="${file%.*}"
        new_name=$(echo "$filename" | caseshift --to kebab --quiet)
        new_file="${new_name}.jsx"
        echo "  $file → $new_file"
    fi
done
echo ""

# Example: Rename with pattern matching
cd "$DEMO_DIR"
echo "=== Example: Selective Renaming ==="
echo ""
echo "Only rename files ending with 'Controller'..."

# Find files with specific pattern
for file in *Controller.js; do
    if [ -f "$file" ]; then
        filename="${file%.*}"
        new_name=$(echo "$filename" | caseshift --to snake --quiet)
        new_file="${new_name}.js"
        echo "  $file → $new_file"
    fi
done
echo ""

# Cleanup demo
echo "=== Real-World Usage Script ==="
echo ""
cat << 'EOF'
#!/bin/bash
# Save this as: rename_project.sh
# Make executable: chmod +x rename_project.sh

# Configuration
TARGET_CASE="kebab"  # Change to: snake, camel, pascal, etc.
FILE_EXTENSION="js"  # Change to your file type
DRY_RUN=true        # Set to false to actually rename files

echo "Renaming *.$FILE_EXTENSION files to $TARGET_CASE case..."

for file in *.$FILE_EXTENSION; do
    if [ -f "$file" ]; then
        filename="${file%.*}"
        new_name=$(echo "$filename" | caseshift --to "$TARGET_CASE" --quiet)
        new_file="${new_name}.${FILE_EXTENSION}"

        if [ "$file" != "$new_file" ]; then
            echo "$file → $new_file"

            if [ "$DRY_RUN" = false ]; then
                mv "$file" "$new_file"
                echo "  ✅ Renamed"
            else
                echo "  ℹ️  Dry run (not renamed)"
            fi
        fi
    fi
done

if [ "$DRY_RUN" = true ]; then
    echo ""
    echo "This was a dry run. Set DRY_RUN=false to actually rename files."
fi
EOF

echo ""
echo "=== Git Integration Example ==="
echo ""
cat << 'EOF'
# Rename files and update git
for file in *.js; do
    if [ -f "$file" ]; then
        filename="${file%.*}"
        new_name=$(echo "$filename" | caseshift --to kebab --quiet)
        new_file="${new_name}.js"

        if [ "$file" != "$new_file" ]; then
            git mv "$file" "$new_file"
            echo "Git renamed: $file → $new_file"
        fi
    fi
done

git commit -m "refactor: rename files to kebab-case convention"
EOF

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Demo complete!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 Key Takeaways:"
echo "  • Always test with dry run first"
echo "  • Use git mv for version-controlled files"
echo "  • Backup important files before bulk renaming"
echo "  • Consider using find for recursive renaming"
echo ""
echo "📁 Demo files created in: $DEMO_DIR"
echo "   View with: ls -R $DEMO_DIR"
echo ""
echo "🧹 Cleanup: rm -rf $DEMO_DIR"
echo ""
