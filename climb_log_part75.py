# === Stage 75: События приложения ===
# Project: ClimbLog
from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from typing import Callable, Dict, List, Optional


class Grade(Enum):
    YDS = "YDS"
    FR = "FR"
    UIAA = "UIAA"


@dataclass
class Route:
    name: str
    grade: Grade
    length: float
    first_ascent: date


@dataclass
class Attempt:
    route_name: str
    date: date
    succeeded: bool


class ClimbingEvent:
    def __init__(self, route: Route) -> None:
        self.route = route

    def __repr__(self) -> str:
        return (
            f"ClimbingEvent(route_name={self.route.name!r}, "
            f"grade={self.route.grade.value!r}, "
            f"length={self.route.length:g}, "
            f"first_ascent={self.route.first_ascent})"
        )


class ClimbLog:
    def __init__(self) -> None:
        self._routes: Dict[str, Route] = {}
        self._attempts: Dict[str, List[Attempt]] = {}
        self._subscribers: List[Callable[[ClimbingEvent], None]] = []

    def subscribe(self, handler: Callable[[ClimbingEvent], None]) -> None:
        self._subscribers.append(handler)

    def _notify(self, event: ClimbingEvent) -> None:
        for handler in list(self._subscribers):
            handler(event)

    def add_route(self, route: Route) -> None:
        self._routes[route.name] = route
        event = ClimbingEvent(route)
        self._notify(event)

    def remove_route(self, name: str) -> None:
        if name not in self._routes:
            return
        del self._routes[name]
        if name in self._attempts:
            del self._attempts[name]
        event = ClimbingEvent(Route(name, Grade.YDS, 0.0, date(1970, 1, 1)))
        self._notify(event)

    def record_attempt(self, route_name: str, attempt: Attempt) -> None:
        self._attempts.setdefault(route_name, []).append(attempt)

    def get_route(self, name: str) -> Optional[Route]:
        return self._routes.get(name)

    def get_attempts(self, route_name: str) -> List[Attempt]:
        return list(self._attempts.get(route_name, []))

    def get_all_routes(self) -> List[Route]:
        return list(self._routes.values())
