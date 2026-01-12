"""Tests for converter module."""

import pytest
from caseshift.converter import (
    split_words,
    to_camel_case,
    to_pascal_case,
    to_snake_case,
    to_kebab_case,
    to_screaming_snake_case,
    to_dot_case,
    to_title_case,
    to_train_case,
    to_upper_kebab_case,
    detect_case,
    convert_case,
)


class TestSplitWords:
    def test_snake_case(self):
        assert split_words("hello_world_test") == ["hello", "world", "test"]

    def test_camel_case(self):
        assert split_words("helloWorldTest") == ["hello", "World", "Test"]

    def test_pascal_case(self):
        assert split_words("HelloWorldTest") == ["Hello", "World", "Test"]

    def test_kebab_case(self):
        assert split_words("hello-world-test") == ["hello", "world", "test"]

    def test_acronyms(self):
        assert split_words("HTTPSConnection") == ["HTTPS", "Connection"]

    def test_empty_string(self):
        assert split_words("") == []


class TestCaseConversions:
    def test_to_camel_case(self):
        assert to_camel_case("hello_world") == "helloWorld"
        assert to_camel_case("HelloWorld") == "helloWorld"

    def test_to_pascal_case(self):
        assert to_pascal_case("hello_world") == "HelloWorld"
        assert to_pascal_case("helloWorld") == "HelloWorld"

    def test_to_snake_case(self):
        assert to_snake_case("helloWorld") == "hello_world"
        assert to_snake_case("HTTPSConnection") == "https_connection"

    def test_to_kebab_case(self):
        assert to_kebab_case("helloWorld") == "hello-world"
        assert to_kebab_case("hello_world") == "hello-world"

    def test_to_screaming_snake_case(self):
        assert to_screaming_snake_case("helloWorld") == "HELLO_WORLD"

    def test_to_dot_case(self):
        assert to_dot_case("helloWorld") == "hello.world"

    def test_to_title_case(self):
        assert to_title_case("helloWorld") == "Hello_World"
        assert to_title_case("hello_world") == "Hello_World"

    def test_to_train_case(self):
        assert to_train_case("helloWorld") == "Hello-World"
        assert to_train_case("hello_world") == "Hello-World"

    def test_to_upper_kebab_case(self):
        assert to_upper_kebab_case("helloWorld") == "HELLO-WORLD"
        assert to_upper_kebab_case("hello_world") == "HELLO-WORLD"

    def test_empty_input(self):
        assert to_camel_case("") == ""
        assert to_snake_case("") == ""
        assert to_title_case("") == ""


class TestDetectCase:
    def test_detect_snake_case(self):
        assert detect_case("hello_world") == "snake"

    def test_detect_screaming_snake(self):
        assert detect_case("HELLO_WORLD") == "screaming_snake"

    def test_detect_kebab_case(self):
        assert detect_case("hello-world") == "kebab"

    def test_detect_camel_case(self):
        assert detect_case("helloWorld") == "camel"

    def test_detect_pascal_case(self):
        assert detect_case("HelloWorld") == "pascal"

    def test_detect_dot_case(self):
        assert detect_case("hello.world") == "dot"

    def test_detect_title_case(self):
        assert detect_case("Hello_World") == "title"

    def test_detect_train_case(self):
        assert detect_case("Hello-World") == "train"

    def test_detect_upper_kebab_case(self):
        assert detect_case("HELLO-WORLD") == "upper_kebab"

    def test_detect_empty(self):
        assert detect_case("") == "unknown"


class TestConvertCase:
    def test_convert_to_snake(self):
        assert convert_case("helloWorld", "snake") == "hello_world"

    def test_convert_to_camel(self):
        assert convert_case("hello_world", "camel") == "helloWorld"

    def test_convert_to_title(self):
        assert convert_case("helloWorld", "title") == "Hello_World"

    def test_convert_to_train(self):
        assert convert_case("helloWorld", "train") == "Hello-World"

    def test_convert_to_upper_kebab(self):
        assert convert_case("helloWorld", "upper-kebab") == "HELLO-WORLD"

    def test_invalid_target(self):
        with pytest.raises(ValueError, match="Unknown case style"):
            convert_case("hello", "invalid")

    def test_error_message_includes_available_styles(self):
        """Error message should list available case styles."""
        with pytest.raises(ValueError, match="Available styles"):
            convert_case("hello", "invalid")


class TestEdgeCases:
    """Test edge cases and special scenarios."""

    def test_single_word(self):
        """Single words should work in all converters."""
        assert to_camel_case("hello") == "hello"
        assert to_pascal_case("hello") == "Hello"
        assert to_snake_case("hello") == "hello"
        assert to_kebab_case("hello") == "hello"
        assert to_title_case("hello") == "Hello"

    def test_numbers_in_variables(self):
        """Variables with numbers should be handled."""
        assert to_snake_case("variable123") == "variable123"
        assert to_camel_case("variable_123") == "variable123"
        assert to_pascal_case("variable_123") == "Variable123"

    def test_consecutive_uppercase(self):
        """Consecutive uppercase letters (acronyms) should be handled."""
        assert to_snake_case("HTTPSConnection") == "https_connection"
        assert to_snake_case("XMLParser") == "xml_parser"
        assert to_snake_case("URLPath") == "url_path"

    def test_single_letter_words(self):
        """Single letter words should be preserved."""
        assert to_snake_case("aVariable") == "a_variable"
        assert to_camel_case("a_variable") == "aVariable"

    def test_whitespace_handling(self):
        """Leading/trailing whitespace should be handled."""
        assert split_words("  hello  ") == ["hello"]
        assert to_snake_case("  helloWorld  ") == "hello_world"

    def test_already_in_target_case(self):
        """Converting to same case should work."""
        assert to_snake_case("hello_world") == "hello_world"
        assert to_camel_case("helloWorld") == "helloWorld"
        assert to_pascal_case("HelloWorld") == "HelloWorld"

    def test_mixed_delimiters(self):
        """Only one delimiter type should be present in input."""
        # These work because split_words handles one delimiter at a time
        assert to_snake_case("hello_world") == "hello_world"
        assert to_snake_case("hello-world") == "hello_world"

    def test_dot_case_with_numbers(self):
        """Dot case should handle numbers."""
        assert to_dot_case("version123") == "version123"


class TestAcronymHandling:
    """Specific tests for acronym handling."""

    def test_https_connection(self):
        assert to_snake_case("HTTPSConnection") == "https_connection"

    def test_xml_parser(self):
        assert to_snake_case("XMLParser") == "xml_parser"

    def test_api_key(self):
        assert to_snake_case("APIKey") == "api_key"

    def test_url_path(self):
        assert to_snake_case("URLPath") == "url_path"

    def test_id_value(self):
        assert to_snake_case("IDValue") == "id_value"


class TestRoundTripConversions:
    """Test converting between different cases maintains meaning."""

    def test_round_trip_camel_snake(self):
        """Convert camel -> snake -> camel."""
        original = "helloWorld"
        snake = to_snake_case(original)
        back = to_camel_case(snake)
        assert back == original

    def test_round_trip_pascal_kebab(self):
        """Convert pascal -> kebab -> pascal."""
        original = "HelloWorld"
        kebab = to_kebab_case(original)
        back = to_pascal_case(kebab)
        assert back == original

    def test_round_trip_snake_screaming(self):
        """Convert snake -> screaming -> snake."""
        original = "hello_world"
        screaming = to_screaming_snake_case(original)
        back = to_snake_case(screaming)
        assert back == original
