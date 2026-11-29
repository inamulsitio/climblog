# === Stage 27: Прогресс по категориям ===
# Project: ClimbLog
from collections import Counter
from datetime import date


def count_by_category(attempts):
    """Return the number of completed routes grouped by difficulty category.

    A route is considered completed when at least one attempt has the
    ``finished`` flag set to True.  The difficulty category is taken from
    the associated route.  Attempts without a route are ignored.
    """
    completed = [
        attempt for attempt in attempts if attempt.finished
    ]
    categories = Counter(
        attempt.route.category for attempt in completed if attempt.route
    )
    return dict(sorted(categories.items()))


def progress_report(attempts, today=None):
    """Summarise overall progress across the given attempts.

    The report contains the total number of attempts, the number of
    finished routes, the list of categories with their counts and, when
    ``today`` is supplied, the date of the most recent attempt.
    """
    today = today or date.today()
    finished = [a for a in attempts if a.finished]
    by_category = count_by_category(attempts)
    latest = max(
        (a.date for a in attempts if a.date),
        default=None,
    )
    return {
        "total_attempts": len(attempts),
        "finished_routes": len(finished),
        "by_category": by_category,
        "latest_attempt": latest,
    }


class Attempt:
    """A single climbing attempt on a route."""

    def __init__(self, route, finished, date):
        self.route = route
        self.finished = finished
        self.date = date


class Route:
    """A climbing route with its difficulty category and length."""

    def __init__(self, name, category, length, date):
        self.name = name
        self.category = category
        self.length = length
        self.date = date
