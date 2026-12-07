# === Stage 44: Табличный вывод ===
# Project: ClimbLog
import textwrap


def format_climb_table(climbs):
    """Render a list of climbs as an aligned, wrapped console table."""
    if not climbs:
        return "No climbs recorded yet."

    columns = [
        ("Route",   lambda c: c["route"]),
        ("Grade",   lambda c: c["grade"]),
        ("Length",  lambda c: c["length"]),
        ("Date",    lambda c: c["date"]),
        ("Status",  lambda c: c["status"]),
    ]

    headers = [col[0] for col in columns]
    widths = [len(h) for h in headers]

    rows = []
    for climb in climbs:
        row = [str(col[1](climb)) for col in columns]
        rows.append(row)

    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))

    wrapped_rows = []
    for row in rows:
        wrapped = []
        for i, cell in enumerate(row):
            cell = " ".join(
                textwrap.wrap(cell, width=widths[i], break_long_words=False)
            )
            wrapped.append(cell)
        wrapped_rows.append(wrapped)

    lines = []
    header_line = "  ".join(h.ljust(widths[i]) for i, h in enumerate(headers))
    lines.append(header_line)
    lines.append("  ".join("-" * widths[i] for i in range(len(headers))))

    for row in wrapped_rows:
        for i in range(len(row)):
            if i < len(row) - 1:
                lines.append(
                    row[i].ljust(widths[i]) + "  " + row[i + 1]
                )
            else:
                lines.append(row[i].ljust(widths[i]))

    return "\n".join(lines)
