# === Stage 69: Проверки на случайных данных ===
# Project: ClimbLog
import random
from datetime import date


def generate_random_climb(name, category, length, climb_date):
    """Generate a random climb entry for property testing."""
    categories = ["Trad", "Sport", "Boulder", "Lead"]
    return {
        "name": name,
        "category": random.choice(categories),
        "length": random.randint(10, 60),
        "climb_date": climb_date,
    }


def generate_random_attempt(climb_name, success, attempt_number):
    """Generate a random attempt entry for property testing."""
    return {
        "climb_name": climb_name,
        "success": success,
        "attempt_number": attempt_number,
        "grade": random.uniform(4.0, 6.0),
        "date": date.today(),
    }


def test_climb_properties(climbs):
    """Assert basic properties over a list of random climbs."""
    for climb in climbs:
        assert isinstance(climb["name"], str)
        assert climb["category"] in ["Trad", "Sport", "Boulder", "Lead"]
        assert isinstance(climb["length"], int)
        assert 0 < climb["length"] <= 100
        assert isinstance(climb["climb_date"], date)


def test_attempt_properties(attempts):
    """Assert basic properties over a list of random attempts."""
    for attempt in attempts:
        assert isinstance(attempt["climb_name"], str)
        assert attempt["success"] in (True, False)
        assert isinstance(attempt["attempt_number"], int)
        assert attempt["attempt_number"] >= 1
        assert isinstance(attempt["grade"], float)
        assert 0.0 <= attempt["grade"] <= 7.0
        assert isinstance(attempt["date"], date)


def run_randomized_properties(seed):
    """Run property tests against data generated with a fixed seed."""
    random.seed(seed)
    climbs = [
        generate_random_climb(f"Climb {i}", "Sport", random.randint(10, 60),
                              date(2024, 1, 1))
        for i in range(20)
    ]
    attempts = [
        generate_random_attempt(
            climbs[i % len(climbs)]["name"],
            random.choice([True, False]),
            i + 1,
        )
        for i in range(20)
    ]
    test_climb_properties(climbs)
    test_attempt_properties(attempts)
    return climbs, attempts
