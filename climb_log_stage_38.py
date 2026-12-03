# === Stage 38: Экспорт в CSV ===
# Project: ClimbLog
import csv
import io
from datetime import date


def route_to_row(route):
    return {
        'name': route.name,
        'category': route.category,
        'length': route.length,
        'date': route.date.isoformat() if isinstance(route.date, date) else str(route.date),
    }


def export_routes_to_csv(routes):
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=['name', 'category', 'length', 'date'], quoting=csv.QUOTE_MINIMAL, extrasaction='ignore')
    writer.writeheader()
    for route in routes:
        writer.writerow(route_to_row(route))
    return buffer.getvalue()


if __name__ == '__main__':
    sample = [
        {'name': 'The Nose', 'category': '5.10a', 'length': 240, 'date': date(2024, 1, 15)},
        {'name': 'C4b', 'category': '5.11c', 'length': 180, 'date': date(2024, 2, 3)},
    ]
    print(export_routes_to_csv(sample))
