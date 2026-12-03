# === Stage 35: Сериализация ===
# Project: ClimbLog
# climblog/serialization.py
# Serialization helpers for Route and Attempt records.
# Converts entities to plain dicts and back, with format-version checks.

FORMAT_VERSION = 1


class SerializationError(Exception):
    """Raised when a payload cannot be (de)serialized."""


def serialize_route(route):
    """Return a dict representation of a Route with a version tag."""
    if not isinstance(route, dict) or "name" not in route:
        raise SerializationError("Invalid route payload")
    return {
        "version": FORMAT_VERSION,
        "type": "route",
        "name": route["name"],
        "grade": route.get("grade"),
        "length_m": route.get("length_m"),
        "date": route.get("date"),
    }


def serialize_attempt(attempt):
    """Return a dict representation of an Attempt with a version tag."""
    if not isinstance(attempt, dict) or "route_name" not in attempt:
        raise SerializationError("Invalid attempt payload")
    return {
        "version": FORMAT_VERSION,
        "type": "attempt",
        "route_name": attempt["route_name"],
        "grade": attempt.get("grade"),
        "result": attempt.get("result"),
        "date": attempt.get("date"),
        "belay": attempt.get("belay"),
    }


def deserialize_route(payload):
    """Rebuild a Route dict from a serialized payload."""
    if not isinstance(payload, dict):
        raise SerializationError("Route payload must be a dict")
    if payload.get("version") != FORMAT_VERSION:
        raise SerializationError("Unsupported route format version")
    if payload.get("type") != "route":
        raise SerializationError("Route payload has wrong type")
    return {
        "name": payload["name"],
        "grade": payload.get("grade"),
        "length_m": payload.get("length_m"),
        "date": payload.get("date"),
    }


def deserialize_attempt(payload):
    """Rebuild an Attempt dict from a serialized payload."""
    if not isinstance(payload, dict):
        raise SerializationError("Attempt payload must be a dict")
    if payload.get("version") != FORMAT_VERSION:
        raise SerializationError("Unsupported attempt format version")
    if payload.get("type") != "attempt":
        raise SerializationError("Attempt payload has wrong type")
    return {
        "route_name": payload["route_name"],
        "grade": payload.get("grade"),
        "result": payload.get("result"),
        "date": payload.get("date"),
        "belay": payload.get("belay"),
    }
