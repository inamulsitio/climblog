# === Stage 70: Проверка целостности ===
# Project: ClimbLog
"""
climb_integrity.py

Data integrity checks and simple auto-correction for ClimbLog.
Each route and attempt is validated, and trivial problems (empty
fields, bad date formats, missing grades) are fixed in place.
"""

import datetime


def sanitize_date(value):
    """Return a normalized date string 'YYYY-MM-DD' or empty string."""
    if not value or not isinstance(value, str):
        return ""
    value = value.strip()
    if not value:
        return ""
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y", "%d-%m-%Y"):
        try:
            parsed = datetime.datetime.strptime(value, fmt)
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def sanitize_name(value):
    """Return a cleaned route name, empty string if missing."""
    if value is None:
        return ""
    cleaned = str(value).strip()
    if len(cleaned) < 2:
        return ""
    return cleaned


def sanitize_category(value):
    """Return a cleaned difficulty grade, empty string if missing."""
    if value is None:
        return ""
    cleaned = str(value).strip()
    if not cleaned:
        return ""
    return cleaned


def sanitize_length(value):
    """Return a positive float length in meters, 0.0 if invalid."""
    if value is None:
        return 0.0
    try:
        length = float(value)
    except (TypeError, ValueError):
        return 0.0
    if length <= 0:
        return 0.0
    return round(length, 2)


def sanitize_attempt(value):
    """Return a boolean whether the climb was completed."""
    if value is None:
        return False
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value > 0
    return str(value).strip().lower() in ("1", "yes", "true", "done")


def validate_route(route):
    """Return a list of integrity problems found in a route dict."""
    problems = []
    name = route.get("name")
    if not name or not isinstance(name, str):
        problems.append("name is missing")
    grade = route.get("grade")
    if not grade or not isinstance(grade, str):
        problems.append("grade is missing")
    length = route.get("length")
    if not isinstance(length, (int, float)) or float(length) <= 0:
        problems.append("length is invalid")
    date = route.get("date")
    if not date or not isinstance(date, str):
        problems.append("date is missing")
    return problems


def validate_attempt(attempt):
    """Return a list of integrity problems found in an attempt dict."""
    problems = []
    if not isinstance(attempt, dict):
        return ["attempt is not a mapping"]
    route_id = attempt.get("route_id")
    if not route_id:
        problems.append("route_id is missing")
    date = attempt.get("date")
    if not date or not isinstance(date, str):
        problems.append("date is missing")
    return problems


def repair_route(route):
    """Auto-correct trivial problems in a route dict in place."""
    route["name"] = sanitize_name(route.get("name"))
    route["grade"] = sanitize_category(route.get("grade"))
    route["length"] = sanitize_length(route.get("length"))
    route["date"] = sanitize_date(route.get("date"))
    return route


def repair_attempt(attempt):
    """Auto-correct trivial problems in an attempt dict in place."""
    attempt["route_id"] = str(attempt.get("route_id", "")).strip()
    attempt["date"] = sanitize_date(attempt.get("date"))
    attempt["completed"] = sanitize_attempt(attempt.get("completed"))
    return attempt


def repair_collection(collection):
    """Repair a collection of routes and attempts in place."""
    repaired_routes = []
    repaired_attempts = []
    for entry in collection:
        if isinstance(entry, dict) and "name" in entry:
            repair_route(entry)
            repaired_routes.append(entry)
        elif isinstance(entry, dict) and "route_id" in entry:
            repair_attempt(entry)
            repaired_attempts.append(entry)
    return repaired_routes, repaired_attempts


def detect_duplicate_routes(routes):
    """Return a list of duplicate route names found in the collection."""
    seen = {}
    duplicates = []
    for route in routes:
        name = route.get("name")
        if name and name in seen:
            if name not in duplicates:
                duplicates.append(name)
        elif name:
            seen[name] = route
    return duplicates


def detect_orphan_attempts(attempts, route_names):
    """Return attempt route_ids that do not match any known route name."""
    known = set(name for name in route_names if name)
    orphans = []
    for attempt in attempts:
        route_id = attempt.get("route_id")
        if route_id and route_id not in known:
            orphans.append(route_id)
    return orphans


def integrity_report(routes, attempts):
    """Summarize integrity issues across routes and attempts."""
    route_problems = []
    for route in routes:
        route_problems.extend(validate_route(route))
    attempt_problems = []
    for attempt in attempts:
        attempt_problems.extend(validate_attempt(attempt))
    duplicates = detect_duplicate_routes(routes)
    orphans = detect_orphan_attempts(attempts, [r.get("name") for r in routes])
    return {
        "route_problems": route_problems,
        "attempt_problems": attempt_problems,
        "duplicate_routes": duplicates,
        "orphan_attempts": orphans,
    }
