# === Stage 55: Режим dry-run ===
# Project: ClimbLog
def render_diff_record(record, new_value):
    """Render a single changing field as an old->new diff line."""
    old = record.get("value")
    new = new_value
    if old == new:
        return None
    return f"  {old} -> {new}"


def render_diff_route(route, new_value):
    """Render a diff for a route record, showing changed fields."""
    changed = render_diff_record(route, new_value)
    if changed is None:
        return None
    title = route.get("name") or "<unnamed>"
    return f"{title}: {changed}"


def render_diff_attempt(attempt, new_value):
    """Render a diff for an attempt record, showing changed fields."""
    changed = render_diff_record(attempt, new_value)
    if changed is None:
        return None
    route = attempt.get("route") or "<unknown route>"
    return f"{route}: {changed}"


def collect_route_diffs(routes, changes):
    """Collect diffs for route changes into a formatted list."""
    diffs = []
    for record, new_value in changes:
        diff = render_diff_route(record, new_value)
        if diff is not None:
            diffs.append(diff)
    return diffs


def collect_attempt_diffs(attempts, changes):
    """Collect diffs for attempt changes into a formatted list."""
    diffs = []
    for record, new_value in changes:
        diff = render_diff_attempt(record, new_value)
        if diff is not None:
            diffs.append(diff)
    return diffs


def format_dry_run_summary(title, route_diffs, attempt_diffs):
    """Build a human-readable dry-run summary for the given changes."""
    lines = [f"Dry-run: {title}"]
    if route_diffs:
        lines.append("Routes:")
        lines.extend(route_diffs)
    if attempt_diffs:
        lines.append("Attempts:")
        lines.extend(attempt_diffs)
    if not route_diffs and not attempt_diffs:
        lines.append("Nothing would change.")
    return "\n".join(lines)


def print_dry_run_summary(title, route_diffs, attempt_diffs):
    """Print a dry-run summary to standard output."""
    summary = format_dry_run_summary(title, route_diffs, attempt_diffs)
    print(summary)
    print("No changes were made.")
