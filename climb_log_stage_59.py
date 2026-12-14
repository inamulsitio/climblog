# === Stage 59: Шаблоны записей ===
# Project: ClimbLog
from dataclasses import dataclass, field
from datetime import date


@dataclass(frozen=True)
class Route:
    """A climbing route: name, category, length, and date."""

    name: str
    category: str
    length: float
    date: date


def make_route(name, category, length, date_obj):
    """Build a Route directly."""
    return Route(name, category, length, date_obj)


def make_route_for_category(category, length, date_obj, name="Unnamed Route"):
    """Create a Route by overriding specific fields of the base template."""
    return Route(
        name=name,
        category=category,
        length=length,
        date=date_obj,
    )


def make_route_for_category_with_defaults(category, date_obj, name="Unnamed Route", length=0.0):
    """Create a Route overriding some fields while keeping base defaults."""
    return Route(
        name=name,
        category=category,
        length=length,
        date=date_obj,
    )


def demonstrate():
    """Show how the template and its overrides are applied."""
    base = make_route("The Crux", "Hard", 12.5, date(2024, 1, 15))
    print(base)

    easy = make_route_for_category("Easy", 8.0, date(2024, 2, 1))
    print(easy)

    custom = make_route_for_category_with_defaults(
        category="Medium",
        date_obj=date(2024, 3, 1),
        name="Custom Route",
        length=10.0,
    )
    print(custom)


if __name__ == "__main__":
    demonstrate()
