# === Stage 28: Прогноз сроков ===
# Project: ClimbLog
from datetime import datetime, timedelta


def forecast_next_dates(route, count=3):
    """Return a list of upcoming date strings to plan the next attempts.

    The forecast is derived from the route's own history of attempts.
    If the route has been climbed before, we spread the upcoming dates
    evenly across the gap between the last successful and last attempt.
    If there is no history yet, we fall back to a sensible default cadence
    (one attempt per week) so the user still has concrete planning dates.
    """
    last = route.attempts[-1] if route.attempts else None
    if last:
        interval = (last.date - route.date).days
        if interval <= 0:
            interval = 7
        step = interval / max(count - 1, 1)
        base = last.date + timedelta(days=1)
        return [
            (base + timedelta(days=step * i)).strftime("%Y-%m-%d")
            for i in range(count)
        ]
    cadence = timedelta(days=7)
    return [
        (route.date + timedelta(days=7 * i)).strftime("%Y-%m-%d")
        for i in range(count)
    ]
