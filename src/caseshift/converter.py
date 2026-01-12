"""Core conversion logic for variable naming conventions."""

import re
from typing import List


def split_words(text: str) -> List[str]:
    """Split text into words handling various case styles and acronyms.

    This function intelligently splits variable names into individual words,
    handling different delimiters (_, -, .) and camelCase/PascalCase patterns.
    It also handles acronyms correctly (e.g., HTTPSConnection -> ["HTTPS", "Connection"]).

    Args:
        text: Input text to split into words

    Returns:
        List of words extracted from the input text

    Examples:
        >>> split_words("hello_world")
        ['hello', 'world']
        >>> split_words("helloWorld")
        ['hello', 'World']
        >>> split_words("HTTPSConnection")
        ['HTTPS', 'Connection']
        >>> split_words("hello-world-test")
        ['hello', 'world', 'test']
    """
    text = text.strip()
    
    if "_" in text:
        return [w for w in text.split("_") if w]
    elif "-" in text:
        return [w for w in text.split("-") if w]
    elif "." in text:
        return [w for w in text.split(".") if w]
    
    words = []
    current = []
    
    for i, char in enumerate(text):
        if char.isupper():
            if current and (not current[-1].isupper() or 
                          (i + 1 < len(text) and text[i + 1].islower())):
                words.append("".join(current))
                current = [char]
            else:
                current.append(char)
        else:
            current.append(char)
    
    if current:
        words.append("".join(current))
    
    return [w for w in words if w]


def to_camel_case(text: str) -> str:
    """Convert to camelCase.

    First word is lowercase, subsequent words are capitalized with no separators.

    Args:
        text: Input text in any case style

    Returns:
        Text converted to camelCase

    Examples:
        >>> to_camel_case("hello_world")
        'helloWorld'
        >>> to_camel_case("HelloWorld")
        'helloWorld'
        >>> to_camel_case("hello-world-test")
        'helloWorldTest'
    """
    words = split_words(text)
    if not words:
        return ""
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])


def to_pascal_case(text: str) -> str:
    """Convert to PascalCase.

    All words are capitalized with no separators.

    Args:
        text: Input text in any case style

    Returns:
        Text converted to PascalCase

    Examples:
        >>> to_pascal_case("hello_world")
        'HelloWorld'
        >>> to_pascal_case("helloWorld")
        'HelloWorld'
        >>> to_pascal_case("my-class-name")
        'MyClassName'
    """
    words = split_words(text)
    return "".join(w.capitalize() for w in words)


def to_snake_case(text: str) -> str:
    """Convert to snake_case.

    All words are lowercase and separated by underscores.

    Args:
        text: Input text in any case style

    Returns:
        Text converted to snake_case

    Examples:
        >>> to_snake_case("helloWorld")
        'hello_world'
        >>> to_snake_case("HelloWorld")
        'hello_world'
        >>> to_snake_case("HTTPSConnection")
        'https_connection'
    """
    words = split_words(text)
    return "_".join(w.lower() for w in words)


def to_kebab_case(text: str) -> str:
    """Convert to kebab-case.

    All words are lowercase and separated by hyphens.

    Args:
        text: Input text in any case style

    Returns:
        Text converted to kebab-case

    Examples:
        >>> to_kebab_case("helloWorld")
        'hello-world'
        >>> to_kebab_case("hello_world")
        'hello-world'
        >>> to_kebab_case("MyVariable")
        'my-variable'
    """
    words = split_words(text)
    return "-".join(w.lower() for w in words)


def to_screaming_snake_case(text: str) -> str:
    """Convert to SCREAMING_SNAKE_CASE.

    All words are uppercase and separated by underscores. Commonly used for constants.

    Args:
        text: Input text in any case style

    Returns:
        Text converted to SCREAMING_SNAKE_CASE

    Examples:
        >>> to_screaming_snake_case("helloWorld")
        'HELLO_WORLD'
        >>> to_screaming_snake_case("hello_world")
        'HELLO_WORLD'
        >>> to_screaming_snake_case("myConstant")
        'MY_CONSTANT'
    """
    words = split_words(text)
    return "_".join(w.upper() for w in words)


def to_dot_case(text: str) -> str:
    """Convert to dot.case.

    All words are lowercase and separated by dots.

    Args:
        text: Input text in any case style

    Returns:
        Text converted to dot.case

    Examples:
        >>> to_dot_case("helloWorld")
        'hello.world'
        >>> to_dot_case("hello_world")
        'hello.world'
        >>> to_dot_case("my.property")
        'my.property'
    """
    words = split_words(text)
    return ".".join(w.lower() for w in words)


def to_title_case(text: str) -> str:
    """Convert to Title_Case.

    All words are capitalized and separated by underscores.

    Args:
        text: Input text in any case style

    Returns:
        Text converted to Title_Case

    Examples:
        >>> to_title_case("helloWorld")
        'Hello_World'
        >>> to_title_case("hello_world")
        'Hello_World'
        >>> to_title_case("my-variable")
        'My_Variable'
    """
    words = split_words(text)
    return "_".join(w.capitalize() for w in words)


def to_train_case(text: str) -> str:
    """Convert to Train-Case.

    All words are capitalized and separated by hyphens.

    Args:
        text: Input text in any case style

    Returns:
        Text converted to Train-Case

    Examples:
        >>> to_train_case("helloWorld")
        'Hello-World'
        >>> to_train_case("hello_world")
        'Hello-World'
        >>> to_train_case("myVariable")
        'My-Variable'
    """
    words = split_words(text)
    return "-".join(w.capitalize() for w in words)


def to_upper_kebab_case(text: str) -> str:
    """Convert to UPPER-KEBAB-CASE.

    All words are uppercase and separated by hyphens.

    Args:
        text: Input text in any case style

    Returns:
        Text converted to UPPER-KEBAB-CASE

    Examples:
        >>> to_upper_kebab_case("helloWorld")
        'HELLO-WORLD'
        >>> to_upper_kebab_case("hello_world")
        'HELLO-WORLD'
        >>> to_upper_kebab_case("my-variable")
        'MY-VARIABLE'
    """
    words = split_words(text)
    return "-".join(w.upper() for w in words)


def detect_case(text: str) -> str:
    """Detect the case style of input text.

    Analyzes the input text and returns the detected case style.

    Args:
        text: Input text to analyze

    Returns:
        String representing the detected case style:
        - "snake": snake_case
        - "screaming_snake": SCREAMING_SNAKE_CASE
        - "title": Title_Case
        - "kebab": kebab-case
        - "train": Train-Case
        - "upper_kebab": UPPER-KEBAB-CASE
        - "dot": dot.case
        - "camel": camelCase
        - "pascal": PascalCase
        - "unknown": Unrecognized pattern

    Examples:
        >>> detect_case("hello_world")
        'snake'
        >>> detect_case("helloWorld")
        'camel'
        >>> detect_case("HelloWorld")
        'pascal'
        >>> detect_case("HELLO_WORLD")
        'screaming_snake'
        >>> detect_case("hello-world")
        'kebab'
    """
    if not text:
        return "unknown"

    if "_" in text:
        if text.isupper():
            return "screaming_snake"
        elif text[0].isupper() and any(c.isupper() for c in text[1:]):
            return "title"
        else:
            return "snake"
    elif "-" in text:
        if text.isupper():
            return "upper_kebab"
        elif text[0].isupper() and any(c.isupper() for c in text[1:]):
            return "train"
        else:
            return "kebab"
    elif "." in text:
        return "dot"
    elif text[0].isupper():
        return "pascal"
    elif any(c.isupper() for c in text[1:]):
        return "camel"

    return "unknown"


def convert_case(text: str, target: str) -> str:
    """Convert text to target case style.

    Args:
        text: Input text to convert
        target: Target case style (camel, pascal, snake, kebab, screaming,
                dot, title, train, upper-kebab)

    Returns:
        Converted text in target case style

    Raises:
        ValueError: If target case style is not recognized

    Examples:
        >>> convert_case("myVariable", "snake")
        'my_variable'
        >>> convert_case("hello_world", "camel")
        'helloWorld'
    """
    converters = {
        "camel": to_camel_case,
        "pascal": to_pascal_case,
        "snake": to_snake_case,
        "kebab": to_kebab_case,
        "screaming": to_screaming_snake_case,
        "dot": to_dot_case,
        "title": to_title_case,
        "train": to_train_case,
        "upper-kebab": to_upper_kebab_case,
    }

    converter = converters.get(target)
    if not converter:
        available = ", ".join(converters.keys())
        raise ValueError(
            f"Unknown case style: '{target}'. Available styles: {available}"
        )

    return converter(text)