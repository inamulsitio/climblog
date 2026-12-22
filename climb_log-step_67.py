# === Stage 67: Тесты граничных случаев ===
# Project: ClimbLog
from datetime import datetime

def is_valid_date(value):
    if value is None:
        return False
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False

def is_valid_length(value):
    if value is None:
        return False
    try:
        return float(value) > 0
    except (ValueError, TypeError):
        return False

def is_valid_category(value):
    if value is None or value == "":
        return False
    valid = {"sport", "trad", "aid", "boulder", "speed"}
    return str(value).strip().lower() in valid

def is_valid_name(value):
    if value is None or value == "":
        return False
    return len(str(value).strip()) >= 1

def validate_route(name, category, length, date):
    if not is_valid_name(name):
        return "Route name must be a non-empty string."
    if not is_valid_category(category):
        return "Category must be one of: sport, trad, aid, boulder, speed."
    if not is_valid_length(length):
        return "Length must be a positive number."
    if not is_valid_date(date):
        return "Date must be in YYYY-MM-DD format."
    return None

def truncate_string(text, limit=1000):
    if text is None:
        return ""
    return str(text)[:limit]

def normalize_date(value):
    if is_valid_date(value):
        return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
    return None

def build_sample_routes():
    return [
        {
            "name": "The Crux",
            "category": "sport",
            "length": 25.0,
            "date": "2024-01-15",
        },
        {
            "name": "",
            "category": "trad",
            "length": 30.0,
            "date": "2024-02-20",
        },
        {
            "name": "Overhang Master",
            "category": "boulder",
            "length": 0,
            "date": "2024-03-10",
        },
        {
            "name": "Future Route",
            "category": "speed",
            "length": 27.0,
            "date": "not-a-date",
        },
    ]

if __name__ == "__main__":
    for route in build_sample_routes():
        error = validate_route(
            route["name"],
            route["category"],
            route["length"],
            route["date"],
        )
        if error:
            print(f"Invalid: {route['name']} -> {error}")
        else:
            print(f"Valid: {route['name']} -> {normalize_date(route['date'])}")
