"""
utilities.py

Common reusable helper functions.
"""

import re


def clean_string(value):
    """
    Remove leading/trailing spaces.
    Convert empty values to None.
    """

    if value is None:
        return None

    value = str(value).strip()

    if value == "":
        return None

    return value



def normalize_email(email):
    """
    Normalize email address.
    """

    if not email:
        return None

    return str(email).strip().lower()



def clean_name(name):
    """
    Standardize names.

    Example:
    JOHN smith -> John Smith
    """

    if not name:
        return None

    return " ".join(
        word.capitalize()
        for word in str(name).split()
    )



def remove_special_characters(value):
    """
    Remove special characters.

    Example:
    ABC-123 -> ABC123
    """

    if not value:
        return None

    return re.sub(
        r"[^a-zA-Z0-9]",
        "",
        str(value)
    )



def is_empty(value):
    """
    Check whether value is empty.
    """

    return value is None or str(value).strip() == ""
