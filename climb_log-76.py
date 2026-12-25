# === Stage 76: Вспомогательные функции ===
# Project: ClimbLog
"""ClimbLog stage 76: auxiliary helpers for route and attempt operations."""

from datetime import datetime


def format_date(value):
    """Return a date as YYYY-MM-DD, or empty string for falsy input."""
    if not value:
        return ""
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d")
    return str(value)[:10]


def normalize_grade(grade):
    """Lower-case a grade string and strip surrounding whitespace."""
    if not grade:
        return ""
    return str(grade).strip().lower()


def classify_grade(grade):
    """Return a human-readable difficulty descriptor for a grade."""
    normalized = normalize_grade(grade)
    if not normalized:
        return "unknown"
    if any(symbol in normalized for symbol in ("+", "V", "a", "b")):
        return "hard"
    if any(symbol in normalized for symbol in ("-", "V0", "V1")):
        return "easy"
    return "moderate"


def parse_attempt_date(text):
    """Parse a free-form attempt date into a datetime, or None on failure."""
    if not text:
        return None
    formats = ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y", "%d %b %Y")
    for fmt in formats:
        try:
            return datetime.strptime(text.strip(), fmt)
        except ValueError:
            continue
    return None


def attempt_succeeded(attempt):
    """Return True when an attempt is marked as a successful climb."""
    return bool(attempt.get("success", False))


def route_attempts(route):
    """Yield all attempts recorded for a route, in insertion order."""
    return list(route.get("attempts", []))


def best_attempt(attempts):
    """Return the highest-success-priority attempt from a list of attempts."""
    ordered = sorted(
        attempts,
        key=lambda a: (not attempt_succeeded(a), a.get("grade", "")),
    )
    return ordered[0] if ordered else None


def summarize_route(route):
    """Return a summary dict with counts and the best attempt for a route."""
    attempts = route_attempts(route)
    successes = sum(1 for a in attempts if attempt_succeeded(a))
    return {
        "name": route.get("name", ""),
        "grade": route.get("grade", ""),
        "length": route.get("length", 0),
        "attempts": len(attempts),
        "successes": successes,
        "best": best_attempt(attempts),
    }


def new_attempt(route_name, date=None):
    """Return a fresh attempt record pre-filled with a route name and date."""
    return {
        "route": route_name,
        "date": format_date(date),
        "grade": "",
        "success": False,
        "notes": "",
    }
