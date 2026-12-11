# === Stage 52: Разбор чисел и дат ===
# Project: ClimbLog
from datetime import datetime


class ParseError(ValueError):
    """Raised when a string cannot be parsed into a valid value."""


def parse_int(text, *, name="value"):
    """Parse an integer from a string, returning int or raising ParseError.

    Accepts surrounding whitespace and an optional trailing sign. Empty or
    non-numeric input raises ParseError with a message describing `name`.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ParseError(f"'{name}' is empty")
    try:
        return int(cleaned)
    except ValueError:
        raise ParseError(f"'{name}' is not an integer: {text!r}")


def parse_float(text, *, name="value"):
    """Parse a float from a string, returning float or raising ParseError."""
    cleaned = text.strip()
    if not cleaned:
        raise ParseError(f"'{name}' is empty")
    try:
        return float(cleaned)
    except ValueError:
        raise ParseError(f"'{name}' is not a number: {text!r}")


def parse_date(text, *, name="date"):
    """Parse a date or datetime string into a date object.

    Supports ISO 8601 formats (YYYY-MM-DD and YYYY-MM-DDTHH:MM:SS[.fff]).
    Raises ParseError if the string is empty or cannot be parsed.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ParseError(f"'{name}' is empty")
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M:%S.%f"):
        try:
            return datetime.strptime(cleaned, fmt).date()
        except ValueError:
            continue
    raise ParseError(f"'{name}' is not a valid date: {text!r}")
