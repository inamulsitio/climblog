# === Stage 36: Экспорт в JSON ===
# Project: ClimbLog
import json
from datetime import date


def serialize_route(route: dict) -> dict:
    """Return a JSON-serializable representation of a route."""
    return {
        "name": route["name"],
        "category": route["category"],
        "length": route["length"],
        "date": route["date"].isoformat() if isinstance(route["date"], date) else route["date"],
    }


def serialize_attempt(attempt: dict) -> dict:
    """Return a JSON-serializable representation of a climb attempt."""
    return {
        "route_name": attempt["route_name"],
        "grade": attempt["grade"],
        "outcome": attempt["outcome"],
        "belay": attempt["belay"],
        "date": attempt["date"].isoformat() if isinstance(attempt["date"], date) else attempt["date"],
    }


def export_climb_data(data: dict) -> str:
    """Serialize the full climb log into a formatted JSON string."""
    routes = [serialize_route(route) for route in data["routes"]]
    attempts = [serialize_attempt(attempt) for attempt in data["attempts"]]

    payload = {
        "routes": routes,
        "attempts": attempts,
    }

    return json.dumps(payload, indent=4, sort_keys=True, ensure_ascii=False)
