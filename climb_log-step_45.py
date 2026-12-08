# === Stage 45: Карточка записи ===
# Project: ClimbLog
from datetime import date


class Route:
    def __init__(self, name, category, length, date):
        self.name = name
        self.category = category
        self.length = length
        self.date = date
        self.attempts = []

    def add_attempt(self, attempt):
        self.attempts.append(attempt)

    def to_dict(self):
        return {
            "name": self.name,
            "category": self.category,
            "length": self.length,
            "date": self.date,
            "attempts": [a.to_dict() for a in self.attempts],
        }

    def __repr__(self):
        return f"Route(name={self.name!r}, category={self.category!r}, " \
               f"length={self.length}, date={self.date}, " \
               f"attempts={len(self.attempts)})"


class Attempt:
    def __init__(self, grade, date, success, notes=""):
        self.grade = grade
        self.date = date
        self.success = success
        self.notes = notes

    def to_dict(self):
        return {
            "grade": self.grade,
            "date": self.date,
            "success": self.success,
            "notes": self.notes,
        }

    def __repr__(self):
        return f"Attempt(grade={self.grade!r}, date={self.date}, " \
               f"success={self.success}, notes={self.notes!r})"


def render_route_card(route):
    lines = []
    lines.append(f"Route: {route.name}")
    lines.append(f"  Category: {route.category}")
    lines.append(f"  Length:   {route.length} m")
    lines.append(f"  Date:     {route.date}")
    lines.append(f"  Attempts: {len(route.attempts)}")
    for attempt in route.attempts:
        status = "OK" if attempt.success else "miss"
        lines.append(f"    [{status}] {attempt.grade} on {attempt.date}"
                     f"{(' - ' + attempt.notes) if attempt.notes else ''}")
    return "\n".join(lines)


def build_sample_route():
    route = Route("Bulldozer", "5.12a", 24, date(2024, 3, 15))
    route.add_attempt(Attempt("5.12a", date(2024, 3, 15), True, "Clean send"))
    route.add_attempt(Attempt("5.12b", date(2024, 3, 22), False, "Fingers"))
    return route


if __name__ == "__main__":
    route = build_sample_route()
    print(render_route_card(route))
