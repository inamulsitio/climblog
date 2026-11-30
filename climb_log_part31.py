# === Stage 31: Ключевые метрики ===
# Project: ClimbLog
from datetime import date


def route_progression(route, attempts):
    if not attempts:
        return 0.0
    graded = sum(1 for a in attempts if a["graded"])
    return round(100.0 * graded / len(attempts), 1)


def total_volume(attempts):
    return len(attempts)


def total_graded_volume(attempts):
    return sum(1 for a in attempts if a["graded"])


def longest_streak(attempts):
    if not attempts:
        return 0
    best = current = 0
    for a in attempts:
        if a["graded"]:
            current += 1
            best = max(best, current)
        else:
            current = 0
    return best


def first_climb_date(attempts):
    if not attempts:
        return None
    return min(a["date"] for a in attempts)


def last_climb_date(attempts):
    if not attempts:
        return None
    return max(a["date"] for a in attempts)


def longest_attempt_length(attempts):
    if not attempts:
        return 0
    return max(a["length"] for a in attempts)


def average_attempt_length(attempts):
    if not attempts:
        return 0.0
    return round(sum(a["length"] for a in attempts) / len(attempts), 1)


def summarize(route, attempts):
    lines = [
        "=== ClimbLog Metrics ===",
        f"Route:        {route['name']}",
        f"Category:     {route['category']}",
        f"Length:       {route['length']} m",
        "",
        f"Total attempts:        {total_volume(attempts)}",
        f"Graded attempts:       {total_graded_volume(attempts)}",
        f"Progression rate:      {route_progression(route, attempts)}%",
        f"Longest graded streak: {longest_streak(attempts)}",
        f"First attempt:         {first_climb_date(attempts)}",
        f"Last attempt:          {last_climb_date(attempts)}",
        f"Longest single attempt: {longest_attempt_length(attempts)} m",
        f"Average attempt length: {average_attempt_length(attempts)} m",
    ]
    return "\n".join(lines)
