# === Stage 73: Обработка ошибок верхнего уровня ===
# Project: ClimbLog
from enum import Enum


class AttemptStatus(Enum):
    SUCCESS = "success"
    FAILED = "failed"
    ABANDONED = "abandoned"


class AttemptError(Exception):
    pass


class RouteNotFoundError(AttemptError):
    pass


class ClimbingLogException(Exception):
    pass


def get_route(log, route_id):
    if route_id not in log.routes:
        raise RouteNotFoundError(f"Route '{route_id}' not found")
    return log.routes[route_id]


def create_attempt(log, route_id, grade, date):
    try:
        route = get_route(log, route_id)
    except RouteNotFoundError as exc:
        raise AttemptError(exc)

    if not grade:
        raise AttemptError("Grade must not be empty")

    if not date:
        raise AttemptError("Date must not be empty")

    return Attempt(route_id=route_id, grade=grade, date=date, status=AttemptStatus.FAILED)


def record_attempt(log, attempt_id, route_id, grade, date):
    try:
        if not route_id:
            raise AttemptError("Route ID must not be empty")
        if not grade:
            raise AttemptError("Grade must not be empty")
        if not date:
            raise AttemptError("Date must not be empty")

        return create_attempt(log, route_id, grade, date)
    except AttemptError as exc:
        print(f"Failed to record attempt: {exc}")
        return None
    except ValueError as exc:
        print(f"Invalid input: {exc}")
        return None
    except Exception as exc:
        print(f"Unexpected error: {exc}")
        return None


def finalize_attempt(log, attempt_id, status):
    try:
        if status not in AttemptStatus:
            raise AttemptError(f"Invalid status: {status}")
        attempt = log.attempts.get(attempt_id)
        if not attempt:
            raise AttemptError(f"Attempt '{attempt_id}' not found")
        attempt.status = status
        return attempt
    except AttemptError as exc:
        print(f"Failed to finalize attempt: {exc}")
        return None
    except Exception as exc:
        print(f"Unexpected error: {exc}")
        return None


def get_attempts_for_route(log, route_id):
    try:
        if not route_id:
            raise AttemptError("Route ID must not be empty")
        return [a for a in log.attempts.values() if a.route_id == route_id]
    except AttemptError as exc:
        print(f"Failed to get attempts: {exc}")
        return []
    except Exception as exc:
        print(f"Unexpected error: {exc}")
        return []


def get_successful_attempts(log, route_id):
    try:
        attempts = get_attempts_for_route(log, route_id)
        return [a for a in attempts if a.status == AttemptStatus.SUCCESS]
    except AttemptError as exc:
        print(f"Failed to get successful attempts: {exc}")
        return []
    except Exception as exc:
        print(f"Unexpected error: {exc}")
        return []
