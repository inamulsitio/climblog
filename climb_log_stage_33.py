# === Stage 33: Активность по дням недели ===
# Project: ClimbLog
import collections


DAY_NAMES = ("Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday")


def build_weekly_activity_map(attempts):
    """Return a dict mapping each weekday name to the count of attempts
    logged on that day.

    ``attempts`` is an iterable of attempt records. Each record must expose
    a ``date`` attribute whose ``weekday()`` returns the standard
    ``datetime`` weekday integer (Monday == 0, Sunday == 6).
    """
    counter = collections.Counter()
    for attempt in attempts:
        weekday = attempt.date.weekday()
        counter[DAY_NAMES[weekday]] += 1
    return dict(counter)


def format_activity_map(weekend_included=True, show_totals=True):
    """Build a human-readable weekly activity report.

    The report lists each weekday with the number of attempts logged on
    that day, right-aligned for easy reading. When ``weekend_included``
    is False, the weekend days are omitted. A trailing total line is
    appended when ``show_totals`` is True.
    """
    lines = []
    total = 0
    for name in DAY_NAMES:
        if not weekend_included and name in ("Saturday", "Sunday"):
            continue
        count = build_weekly_activity_map([]).get(name, 0)
        total += count
        lines.append("{:<10} {}".format(name, count))
    if show_totals:
        lines.append("{:<10} {}".format("TOTAL", total))
    return "\n".join(lines)
