# === Stage 39: Сохранение в файл ===
# Project: ClimbLog
import json
import os
import tempfile


class Persistence:
    """Save and load the climb log to a local JSON file with atomic writes."""

    def __init__(self, filename):
        self.filename = filename

    def load(self):
        """Load the full log from disk. Returns an empty list if missing."""
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []

    def save(self, log):
        """Atomically write the log to disk via a temporary file."""
        directory = os.path.dirname(os.path.abspath(self.filename))
        fd, tmp_path = tempfile.mkstemp(prefix=".climblog-", suffix=".json", dir=directory)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(log, f, indent=2, ensure_ascii=False)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp_path, self.filename)
        except BaseException:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            raise
