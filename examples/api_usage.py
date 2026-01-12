#!/usr/bin/env python3
"""Examples of using caseshift as a Python library."""

from caseshift import (
    convert_case,
    detect_case,
    to_camel_case,
    to_snake_case,
    to_pascal_case,
    to_kebab_case,
    to_screaming_snake_case,
    to_dot_case,
    to_title_case,
    to_train_case,
    to_upper_kebab_case,
)


def example_basic_conversion():
    """Basic conversion between case styles."""
    print("=== Basic Conversion ===")

    text = "myVariableName"
    print(f"Original: {text}")
    print(f"Snake case: {to_snake_case(text)}")
    print(f"Kebab case: {to_kebab_case(text)}")
    print(f"Pascal case: {to_pascal_case(text)}")
    print(f"Screaming snake: {to_screaming_snake_case(text)}")
    print()


def example_auto_detection():
    """Demonstrate auto-detection of case style."""
    print("=== Auto-Detection ===")

    examples = [
        "myVariable",
        "MyClass",
        "my_variable",
        "my-variable",
        "MY_CONSTANT",
        "my.property",
        "My_Title_Case",
        "My-Train-Case",
    ]

    for example in examples:
        detected = detect_case(example)
        print(f"{example:20} -> Detected: {detected}")
    print()


def example_batch_processing():
    """Convert multiple variables at once."""
    print("=== Batch Processing ===")

    variables = [
        "firstName",
        "lastName",
        "emailAddress",
        "phoneNumber",
        "dateOfBirth",
    ]

    print("Converting to snake_case:")
    for var in variables:
        print(f"  {var} -> {to_snake_case(var)}")
    print()


def example_api_response_conversion():
    """Convert API response keys to different case styles."""
    print("=== API Response Conversion ===")

    # Simulate API response with camelCase keys
    api_response = {
        "userId": 123,
        "firstName": "John",
        "lastName": "Doe",
        "emailAddress": "john@example.com",
    }

    # Convert to snake_case for Python code
    python_style = {
        to_snake_case(key): value
        for key, value in api_response.items()
    }

    print("Original (camelCase):")
    for key, value in api_response.items():
        print(f"  {key}: {value}")

    print("\nConverted (snake_case):")
    for key, value in python_style.items():
        print(f"  {key}: {value}")
    print()


def example_database_to_code():
    """Convert database column names to code variables."""
    print("=== Database to Code ===")

    db_columns = [
        "user_id",
        "created_at",
        "updated_at",
        "is_active",
        "email_verified",
    ]

    print("Database columns -> JavaScript variables:")
    for col in db_columns:
        js_var = to_camel_case(col)
        print(f"  {col:20} -> {js_var}")
    print()


def example_all_case_styles():
    """Demonstrate all available case styles."""
    print("=== All Case Styles ===")

    text = "myExampleVariable"

    conversions = [
        ("Camel Case", to_camel_case),
        ("Pascal Case", to_pascal_case),
        ("Snake Case", to_snake_case),
        ("Kebab Case", to_kebab_case),
        ("Screaming Snake", to_screaming_snake_case),
        ("Dot Case", to_dot_case),
        ("Title Case", to_title_case),
        ("Train Case", to_train_case),
        ("Upper Kebab", to_upper_kebab_case),
    ]

    print(f"Original: {text}\n")
    for name, converter in conversions:
        result = converter(text)
        print(f"  {name:18} -> {result}")
    print()


def example_error_handling():
    """Demonstrate error handling."""
    print("=== Error Handling ===")

    try:
        # This will raise ValueError - unknown case style
        convert_case("myVariable", "unknown_style")
    except ValueError as e:
        print(f"Caught error: {e}")
    print()


def example_acronym_handling():
    """Show how acronyms are handled."""
    print("=== Acronym Handling ===")

    acronym_examples = [
        "HTTPSConnection",
        "XMLParser",
        "URLPath",
        "IDValue",
        "APIKey",
    ]

    print("Converting acronyms to snake_case:")
    for example in acronym_examples:
        result = to_snake_case(example)
        print(f"  {example:20} -> {result}")
    print()


def example_class_to_filename():
    """Convert class names to file names."""
    print("=== Class Names to File Names ===")

    class_names = [
        "UserController",
        "AuthenticationService",
        "DatabaseConnection",
        "HTTPClient",
    ]

    print("Class names -> File names:")
    for class_name in class_names:
        filename = to_kebab_case(class_name) + ".py"
        print(f"  {class_name:25} -> {filename}")
    print()


if __name__ == "__main__":
    example_basic_conversion()
    example_auto_detection()
    example_batch_processing()
    example_api_response_conversion()
    example_database_to_code()
    example_all_case_styles()
    example_error_handling()
    example_acronym_handling()
    example_class_to_filename()

    print("=" * 50)
    print("All examples completed!")
