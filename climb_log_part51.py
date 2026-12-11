# === Stage 51: Буфер журнала ===
# Project: ClimbLog
"""ClimbLog memory buffer for recent journal messages.

Holds a bounded in-memory ring of the most recent log messages,
discarding the oldest entries once the capacity is reached.
"""

from collections import deque

MAX_LOG_MESSAGES = 100


class LogMessage:
    """A single recent journal message."""

    def __init__(self, route_name, attempt_number, result, note=""):
        self.route_name = route_name
        self.attempt_number = attempt_number
        self.result = result
        self.note = note

    def __repr__(self):
        return (
            f"LogMessage(route={self.route_name!r}, "
            f"attempt={self.attempt_number}, result={self.result!r}, "
            f"note={self.note!r})"
        )


class RecentLogBuffer:
    """Bounded ring buffer of recent climb log messages."""

    def __init__(self, capacity=MAX_LOG_MESSAGES):
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self._messages = deque(maxlen=capacity)

    def add(self, message):
        self._messages.append(message)

    def get_all(self):
        return list(self._messages)

    def get_last(self, count=10):
        if count <= 0:
            count = len(self._messages)
        return list(self._messages)[-count:]

    def __len__(self):
        return len(self._messages)
