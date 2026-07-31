"""
Utility functions used throughout the Expense Tracker API.

These helpers provide consistent normalization of user input
and help avoid duplicated logic across the application.
"""


def normalize_text(value: str) -> str:
    """
    Remove leading and trailing whitespace from text.

    Args:
        value: Input string.

    Returns:
        The trimmed string.
    """
    return value.strip()


def normalize_category(category: str) -> str:
    """
    Normalize category names for case-insensitive comparisons.

    The returned value is:
    - trimmed
    - converted to lowercase using casefold()

    Examples:
        " Food " -> "food"
        "FOOD" -> "food"
        "food" -> "food"

    Args:
        category: Category name.

    Returns:
        Normalized category string.
    """
    return normalize_text(category).casefold()