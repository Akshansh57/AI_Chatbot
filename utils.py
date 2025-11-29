# utils.py

import re

def validate_email(email: str) -> bool:
    """Check if the email format is correct."""
    pattern = r"[^@]+@[^@]+\.[^@]+"
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    """Basic phone validation (10 digits)."""
    pattern = r"\d{10}"
    return bool(re.match(pattern, phone))
