"""
THE GRAND PLATE - Input Validation
===================================
Two small functions that check what the customer typed.

Each returns (is_valid, error_message). The screen decides what to do with
that - these functions just answer the question.
"""


def validate_name(name):
    """A name must not be blank and must contain at least one letter."""
    name = name.strip()
    if name == "":
        return False, "Please enter the customer name."
    if len(name) < 2:
        return False, "Name is too short."
    if not any(character.isalpha() for character in name):
        return False, "Name must contain letters."
    return True, ""


def validate_phone(phone):
    """
    An Indian mobile number: exactly 10 digits, starting 6-9.
    Spaces and dashes are ignored so '98765 43210' is accepted.
    """
    cleaned = phone.replace(" ", "").replace("-", "").strip()
    if cleaned == "":
        return False, "Please enter a phone number."
    if not cleaned.isdigit():
        return False, "Phone number must contain digits only."
    if len(cleaned) != 10:
        return False, "Enter a valid 10-digit phone number."
    if cleaned[0] not in "6789":
        return False, "Indian mobile numbers start with 6, 7, 8 or 9."
    return True, ""


def clean_phone(phone):
    """Strip spaces and dashes so the receipt shows a tidy number."""
    return phone.replace(" ", "").replace("-", "").strip()
