# === Stage 65: Повторяющиеся напоминания ===
# Project: ClimbLog
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from enum import Enum


class Recurrence(Enum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"


@dataclass
class Reminder:
    title: str
    interval: Recurrence
    weekday: int | None = None
    day_of_month: int | None = None
    start: date | None = field(default=None)
    next: date | None = field(default=None)

    def _add_interval(self, current: date) -> date:
        if self.interval == Recurrence.DAILY:
            return current + timedelta(days=self.interval.value)
        if self.interval == Recurrence.WEEKLY:
            return current + timedelta(weeks=self.interval.value)
        if self.interval == Recurrence.MONTHLY:
            return self._add_one_month(current)
        raise ValueError(f"unknown recurrence: {self.interval}")

    @staticmethod
    def _add_one_month(current: date) -> date:
        month_index = current.month - 1 + Reminder.interval.value
        year = current.year + month_index // 12
        month = month_index % 12 + 1
        import calendar

        last_day = calendar.monthrange(year, month)[1]
        day = min(current.day, last_day)
        return date(year, month, day)

    def next_occurrence(self, after: date) -> date:
        if self.next is None or after >= self.next:
            current = self.start if self.start else after
            if self.next is not None and self.next <= current:
                current = self.next
            if self.weekday is not None:
                return self._next_weekday(current, self.weekday)
            if self.day_of_month is not None:
                return self._next_day_of_month(current, self.day_of_month)
            return self._add_interval(current)

    def _next_weekday(self, current: date, target: int) -> date:
        target %= 7
        delta = target - current.weekday()
        if delta <= 0:
            delta += 7
        return current + timedelta(days=delta)

    def _next_day_of_month(self, current: date, target: int) -> date:
        import calendar

        year = current.year
        while True:
            last_day = calendar.monthrange(year, current.month)[1]
            day = min(target, last_day)
            candidate = date(year, current.month, day)
            if candidate > current:
                return candidate
            year += 1
            if current.month == 12:
                current = date(year, 1, 1)
                if candidate > current:
                    return candidate
                continue
            current = date(year, current.month + 1, 1)
