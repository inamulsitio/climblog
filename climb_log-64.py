# === Stage 64: Напоминания ===
# Project: ClimbLog
from dataclasses import dataclass, field
from datetime import date, datetime
from typing import List, Optional, Dict


@dataclass
class Reminder:
    route_id: str
    due_date: date
    route_name: str = ""


@dataclass
class Route:
    name: str
    grade: str
    length_m: float
    climbed_on: Optional[date] = None
    reminders: List[Reminder] = field(default_factory=list)


def add_reminder(route: Route, due_date: date) -> Reminder:
    reminder = Reminder(route_id=route.name, due_date=due_date, route_name=route.name)
    route.reminders.append(reminder)
    return reminder


def remove_reminder(route: Route, due_date: date) -> bool:
    route.reminders = [r for r in route.reminders if r.due_date != due_date]
    return not any(r.due_date == due_date for r in route.reminders)


def is_overdue(reminder: Reminder, today: Optional[date] = None) -> bool:
    today = today or date.today()
    return reminder.due_date < today


def list_overdue_reminders(routes: List[Route], today: Optional[date] = None) -> List[Reminder]:
    today = today or date.today()
    overdue: List[Reminder] = []
    for route in routes:
        for reminder in route.reminders:
            if reminder.due_date < today:
                overdue.append(reminder)
    overdue.sort(key=lambda r: (r.due_date, r.route_name))
    return overdue


def format_reminder(reminder: Reminder) -> str:
    return (
        f"[{reminder.route_name}] due {reminder.due_date.isoformat()}"
    )


def print_overdue_report(routes: List[Route], today: Optional[date] = None) -> None:
    today = today or date.today()
    overdue = list_overdue_reminders(routes, today)
    if not overdue:
        print("No overdue reminders.")
        return
    print(f"{len(overdue)} overdue reminder(s) as of {today.isoformat()}:")
    for reminder in overdue:
        print(format_reminder(reminder))
