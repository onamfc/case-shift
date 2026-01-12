"""Variable case converter for multiple naming conventions."""

__version__ = "0.1.0"
__author__ = "caseshift contributors"

from caseshift.converter import (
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

__all__ = [
    "to_camel_case",
    "to_pascal_case",
    "to_snake_case",
    "to_kebab_case",
    "to_screaming_snake_case",
    "to_dot_case",
    "to_title_case",
    "to_train_case",
    "to_upper_kebab_case",
    "detect_case",
    "convert_case",
]