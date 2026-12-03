# === Stage 37: Импорт из JSON ===
# Project: ClimbLog
import json


def parse_climb_report(json_string):
    """Parse a JSON report and return accepted and rejected climb records.

    The report is a JSON object with a "routes" list. Each route may carry an
    optional "status" field ("accepted" or "rejected"). Records without a
    status are accepted by default. This function returns a tuple of two lists:
    accepted routes and rejected routes, each as plain dicts.
    """
    accepted = []
    rejected = []
    try:
        data = json.loads(json_string)
    except (json.JSONDecodeError, TypeError):
        return accepted, rejected

    if not isinstance(data, dict):
        return accepted, rejected

    routes = data.get("routes")
    if not isinstance(routes, list):
        return accepted, rejected

    for record in routes:
        if not isinstance(record, dict):
            rejected.append(record)
            continue
        status = record.get("status")
        if status == "rejected":
            rejected.append(record)
        elif status == "accepted":
            accepted.append(record)
        else:
            accepted.append(record)

    return accepted, rejected


def normalize_route(route):
    """Normalize a route dict by cleaning up field types.

    Converts the length field to a float and the date field to a string.
    Returns a new dict with normalized values. If the route is not a valid
    dict, returns None.
    """
    if not isinstance(route, dict):
        return None

    name = route.get("name")
    category = route.get("category")
    length = route.get("length")
    date = route.get("date")

    if name is None:
        return None

    normalized = {
        "name": name if isinstance(name, str) else str(name),
        "category": category if isinstance(category, str) else str(category),
        "length": float(length) if isinstance(length, (int, float)) else 0.0,
        "date": str(date) if date is not None else "",
    }
    return normalized


if __name__ == "__main__":
    sample = '''
    {
        "routes": [
            {"name": "The Crux", "category": "hard", "length": 25, "date": "2023-05-01", "status": "accepted"},
            {"name": "Easy Route", "category": "soft", "length": 15, "date": "2023-05-02", "status": "rejected"},
            {"name": "Unlabeled", "category": "medium", "length": 20, "date": "2023-05-03"}
        ]
    }
    '''
    accepted, rejected = parse_climb_report(sample)
    for route in accepted:
        normalized = normalize_route(route)
        if normalized:
            print("Accepted:", normalized)
    for route in rejected:
        print("Rejected:", route)
