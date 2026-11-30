# === Stage 30: Календарная сетка ===
# Project: ClimbLog
from calendar import monthcalendar
from datetime import date


def render_climb_grid(climbs, year, month):
    """Render a calendar grid for a given month, marking successful climbs.

    Args:
        climbs: iterable of attempt records. Each record is a dict (or object)
            with a 'date' attribute/field. A climb is considered successful
            when its 'date' is not None.
        year: int - the year to render.
        month: int - the month to render (1-12).

    Returns:
        str: a text grid. Weekdays start on Monday. Each week is a line with
        up to seven cells. A cell shows the day number, or an uppercase "X"
        when a successful climb happened on that day.
    """
    weeks = monthcalendar(year, month)
    lines = []
    for week in weeks:
        cells = []
        for day_number in week:
            if day_number == 0:
                cells.append("  .")
            else:
                marker = ""
                if any(
                    attempt.date is not None
                    and isinstance(attempt.date, date)
                    and attempt.date.year == year
                    and attempt.date.month == month
                    and attempt.date.day == day_number
                    for attempt in climbs
                ):
                    marker = "X"
                cells.append(f"{marker:3d}")
        lines.append(" ".join(cells))
    return "\n".join(lines)
