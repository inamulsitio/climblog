# === Stage 40: Загрузка из файла ===
# Project: ClimbLog
import json
import os
from datetime import datetime


def load_state(filepath):
    """Load climb log state from a JSON file.

    Returns a dict with the list of routes and list of attempts.
    Handles a missing file (empty log) and a corrupted file (empty log).
    """
    default_state = {"routes": [], "attempts": []}

    if not os.path.exists(filepath):
        return default_state

    try:
        with open(filepath, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (json.JSONDecodeError, UnicodeDecodeError, OSError):
        return default_state

    if not isinstance(data, dict):
        return default_state

    routes = data.get("routes")
    attempts = data.get("attempts")

    if not isinstance(routes, list) or not isinstance(attempts, list):
        return default_state

    return {"routes": routes, "attempts": attempts}


def write_state(filepath, state):
    """Persist the climb log state to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def normalize_route(route):
    """Validate and normalize a single route entry from stored data."""
    required_keys = ("title", "category", "length", "date")
    if not isinstance(route, dict):
        return None
    for key in required_keys:
        if key not in route or route[key] is None:
            return None
    try:
        length = float(route["length"])
        if length <= 0:
            return None
    except (TypeError, ValueError):
        return None
    try:
        parsed_date = datetime.strptime(str(route["date"]), "%Y-%m-%d")
        normalized_date = parsed_date.strftime("%Y-%m-%d")
    except (TypeError, ValueError):
        return None
    return {
        "title": str(route["title"]),
        "category": str(route["category"]),
        "length": length,
        "date": normalized_date,
    }


def sanitize_state(state):
    """Keep only well-formed routes and attempts from stored data."""
    clean_routes = [normalize_route(route) for route in state.get("routes", [])]
    clean_routes = [route for route in clean_routes if route is not None]
    return {"routes": clean_routes, "attempts": state.get("attempts", [])}


def load_state_safe(filepath):
    """Load and sanitize the climb log state, discarding bad entries."""
    raw_state = load_state(filepath)
    return sanitize_state(raw_state)
