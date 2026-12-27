# === Stage 78: Самопроверка ===
# Project: ClimbLog
def validate_route(route: dict) -> list:
    errors = []
    if not route.get("name"):
        errors.append("Route name is empty")
    if not route.get("category"):
        errors.append("Route category is empty")
    if not route.get("length") or float(route["length"]) <= 0:
        errors.append("Route length must be a positive number")
    if not route.get("date"):
        errors.append("Route date is empty")
    return errors


def categorize_difficulty(category: str) -> str:
    aliases = {
        "5a": "5a", "5b": "5b", "5c": "5c", "5d": "5d",
        "6a": "6a", "6b": "6b", "6c": "6c", "6d": "6d",
        "6e": "6e", "6f": "6f", "6a+": "6a+", "7a": "7a",
        "7b": "7b", "7c": "7c", "7a+": "7a+", "8a": "8a",
        "8b": "8b", "8c": "8c", "9a": "9a", "9b": "9b", "9a+": "9a+",
        "v0": "v0", "v1": "v1", "v2": "v2", "v3": "v3", "v4": "v4", "v5": "v5",
    }
    normalized = category.strip().lower()
    return aliases.get(normalized, normalized)


def validate_attempt(attempt: dict, route: dict) -> list:
    errors = []
    if not attempt.get("route_name"):
        errors.append("Attempt references no route")
    elif route.get("name") and attempt["route_name"] != route["name"]:
        errors.append("Attempt route does not match declared route")
    if not attempt.get("date"):
        errors.append("Attempt date is empty")
    if attempt.get("date") and route.get("date"):
        if attempt["date"] < route["date"]:
            errors.append("Attempt date precedes route date")
    return errors


def compute_bolts_count(bolts: list) -> int:
    return len(bolts)


def compute_average_grade(attempts: list) -> float:
    if not attempts:
        return 0.0
    total = sum(float(a.get("grade", 0)) for a in attempts)
    return round(total / len(attempts), 2)


def generate_report(climb_log: dict) -> str:
    routes = climb_log.get("routes", [])
    attempts = climb_log.get("attempts", [])
    lines = [f"Total routes: {len(routes)}", f"Total attempts: {len(attempts)}"]
    for route in routes:
        route_attempts = [a for a in attempts if a.get("route_name") == route.get("name")]
        if route_attempts:
            grades = [a.get("grade", "?") for a in route_attempts]
            lines.append(f"  {route['name']} [{route['category']}] "
                         f"len={route['length']}m -> {len(route_attempts)} attempts: {grades}")
    return "\n".join(lines)


def run_self_check() -> bool:
    sample = {
        "routes": [
            {"name": "The Crux", "category": "6a", "length": 15.0, "date": "2024-05-01"},
            {"name": "Sunrise", "category": "5c", "length": 12.5, "date": "2024-04-20"},
        ],
        "attempts": [
            {"route_name": "The Crux", "grade": "6a", "date": "2024-05-10"},
            {"route_name": "Sunrise", "grade": "5c", "date": "2024-04-25"},
        ],
    }
    route_errors = validate_route(sample["routes"][0])
    attempt_errors = validate_attempt(sample["attempts"][0], sample["routes"][0])
    if route_errors or attempt_errors:
        return False
    report = generate_report(sample)
    if "Total routes: 2" not in report or "Total attempts: 2" not in report:
        return False
    return True


if __name__ == "__main__":
    print(run_self_check())
