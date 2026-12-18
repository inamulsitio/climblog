# === Stage 66: Тесты основных операций ===
# Project: ClimbLog
import unittest

from climblog.model import Route, Grade, Difficulty, Length, Date
from climblog.model.enums import GradeType


class TestRoute(unittest.TestCase):
    def test_create_route(self):
        route = Route(
            name="The Nose",
            category=Grade(GradeType.free, Difficulty.v, 5.12),
            length=Length(40.0),
            date=Date.from_iso("2024-05-01"),
        )
        self.assertEqual(route.name, "The Nose")
        self.assertEqual(route.category.grade, GradeType.free)
        self.assertEqual(route.category.difficulty.value, 5.12)
        self.assertEqual(route.length.value, 40.0)
        self.assertEqual(route.date.year, 2024)
        self.assertEqual(route.date.month, 5)
        self.assertEqual(route.date.day, 1)

    def test_route_requires_name(self):
        with self.assertRaises(ValueError):
            Route(
                name="",
                category=Grade(GradeType.free, Difficulty.v, 5.12),
                length=Length(40.0),
                date=Date.from_iso("2024-05-01"),
            )

    def test_route_requires_category(self):
        with self.assertRaises(ValueError):
            Route(
                name="Unknown",
                category=None,
                length=Length(40.0),
                date=Date.from_iso("2024-05-01"),
            )

    def test_route_requires_length(self):
        with self.assertRaises(ValueError):
            Route(
                name="No Length",
                category=Grade(GradeType.free, Difficulty.v, 5.12),
                length=None,
                date=Date.from_iso("2024-05-01"),
            )

    def test_route_requires_valid_length(self):
        with self.assertRaises(ValueError):
            Route(
                name="Negative Length",
                category=Grade(GradeType.free, Difficulty.v, 5.12),
                length=Length(-5.0),
                date=Date.from_iso("2024-05-01"),
            )

    def test_route_requires_valid_date(self):
        with self.assertRaises(ValueError):
            Route(
                name="Bad Date",
                category=Grade(GradeType.free, Difficulty.v, 5.12),
                length=Length(40.0),
                date=Date.from_iso("2024-13-01"),
            )

    def test_route_requires_category_type(self):
        with self.assertRaises(ValueError):
            Route(
                name="Wrong Category",
                category=Grade(GradeType.unknown, Difficulty.v, 5.12),
                length=Length(40.0),
                date=Date.from_iso("2024-05-01"),
            )


if __name__ == "__main__":
    unittest.main()
