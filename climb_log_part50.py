# === Stage 50: Подбор следующего маршрута ===
# Project: ClimbLog
"""ClimbLog Stage 50: suggest the next route based on the last completed routes.

This module is self-contained and relies only on the standard library.  It
examines the most recent routes that have been completed and proposes a new
route that is slightly harder than the hardest route in that recent window.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

# A difficulty scale inspired by the UIAA / French grades.  Higher numbers are
# harder routes.  The mapping is intentionally small and easy to extend.
DIFFICULTY_GRANULARITY = 0.1


@dataclass(frozen=True)
class Grade:
    """A route grade expressed on a continuous numeric scale."""

    value: float

    def is_harder_than(self, other: "Grade") -> bool:
        return self.value > other.value

    def is_easier_than(self, other: "Grade") -> bool:
        return self.value < other.value

    def next_level(self) -> "Grade":
        """Return a grade one granularity step harder than this one."""
        return Grade(round(self.value + DIFFICULTY_GRANULARITY, 4))


@dataclass(frozen=True)
class Route:
    """A climb defined by a name, its grade, its length and its completion date."""

    name: str
    grade: Grade
    length: float
    completed_at: Optional[str] = None


def _recent_completed(routes: List[Route], window: int = 3) -> List[Route]:
    """Return the most recent *window* routes that have been completed."""
    completed = [route for route in routes if route.completed_at is not None]
    # Keep the last *window* routes in the order they appear in the input.
    return completed[-window:] if len(completed) >= window else completed


def suggest_next_route(routes: List[Route], window: int = 3) -> Optional[Route]:
    """Propose the next route to attempt.

    The suggestion is one difficulty level harder than the hardest route among
    the most recently completed routes.  If there are not enough completed
    routes yet, ``None`` is returned so the user knows to climb more first.
    """
    recent = _recent_completed(routes, window=window)
    if not recent:
        return None

    hardest = max(recent, key=lambda route: route.grade.value)
    return Route(
        name=f"Next push: {hardest.name}",
        grade=hardest.grade.next_level(),
        length=hardest.length,
        completed_at=None,
    )
