# === Stage 77: Демонстрационный сценарий ===
# Project: ClimbLog
def demo():
    """Show the main scenario: routes and attempts."""
    from datetime import date

    class Route:
        def __init__(self, name, grade, length, climbing_date):
            self.name = name
            self.grade = grade
            self.length = length
            self.climbing_date = climbing_date

        def __repr__(self):
            return (f"Route(name={self.name!r}, grade={self.grade!r}, "
                    f"length={self.length!r}, climbing_date={self.climbing_date!r})")

    class Attempt:
        def __init__(self, route, success, grade_estimated):
            self.route = route
            self.success = success
            self.grade_estimated = grade_estimated

        def __repr__(self):
            return (f"Attempt(route={self.route.name!r}, success={self.success}, "
                    f"grade_estimated={self.grade_estimated!r})")

    def add_attempt(log, route, attempt):
        route.attempts.append(attempt)

    def main():
        log = []
        route = Route("Bulldozer", "5.11a", 15.0, date(2024, 5, 12))
        log.append(route)
        add_attempt(log, route, Attempt(route, True, "5.10c"))
        add_attempt(log, route, Attempt(route, False, "5.11b"))
        for entry in log:
            print(entry)

    if __name__ == "__main__":
        main()
