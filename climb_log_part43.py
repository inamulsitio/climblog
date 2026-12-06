# === Stage 43: Отчёт в Markdown ===
# Project: ClimbLog
def export_report_markdown(routes, attempts):
    """Export a climb log report as a Markdown table.

    routes: iterable of route dicts with keys 'name', 'category', 'length', 'date'.
    attempts: iterable of attempt dicts with keys 'route', 'grade', 'date', 'result'.
    """
    route_index = {route["name"]: route for route in routes}
    columns = ["Route", "Category", "Length (m)", "Date", "Attempts"]

    lines = ["# Climb Log Report", ""]
    lines.append("| " + " | ".join(columns) + " |")
    lines.append("| " + " | ".join(["---"] * len(columns)) + " |")

    for route in sorted(route_index.values(), key=lambda r: r["name"]):
        attempts_for_route = [
            attempt for attempt in attempts if attempt["route"] == route["name"]
        ]

        attempts_summary = []
        for attempt in attempts_for_route:
            result = attempt["result"]
            if result == "top":
                attempts_summary.append("✓ " + result)
            elif result == "redpoint":
                attempts_summary.append("▲ " + result)
            else:
                attempts_summary.append(result)

        attempts_display = ", ".join(attempts_summary) if attempts_summary else "—"

        row = [
            route["name"],
            route["category"],
            str(route["length"]),
            route["date"],
            attempts_display,
        ]
        lines.append("| " + " | ".join(row) + " |")

    return "\n".join(lines)


def write_report_markdown(routes, attempts, filename="climb_report.md"):
    """Write a Markdown report to a file and return the number of routes."""
    content = export_report_markdown(routes, attempts)
    with open(filename, "w", encoding="utf-8") as handle:
        handle.write(content)
    return len(list(routes))
