# === Stage 34: Что требует внимания ===
# Project: ClimbLog
from datetime import date


def is_overdue(attempt, today):
    if not attempt.get("protected_until"):
        return False
    return attempt["protected_until"] < today


def is_stuck(attempt, today):
    return attempt.get("stuck") and not is_overdue(attempt, today)


def is_incomplete(attempt):
    return not attempt.get("date") or not attempt.get("route_name")


def summarize_attention(items, today):
    overdue = []
    stuck = []
    incomplete = []
    for item in items:
        if is_overdue(item, today):
            overdue.append(item)
        if is_stuck(item, today):
            stuck.append(item)
        if is_incomplete(item):
            incomplete.append(item)
    return overdue, stuck, incomplete


def format_line(label, items):
    if not items:
        return f"{label}: none"
    return f"{label}: {len(items)}"
