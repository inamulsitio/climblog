# === Stage 41: Ротация резервных копий ===
# Project: ClimbLog
"""ClimbLog - data backup module with rotation.

Stores only the last N backups of the data file,
overwriting the oldest one when the limit is reached.
"""

import os
import shutil
import time
from datetime import datetime


class BackupManager:
    """Manages rotating backups of the climb log data file."""

    def __init__(self, data_path, max_backups):
        self.data_path = data_path
        self.max_backups = max_backups

    def _backup_file(self, source, target):
        """Copy a file, creating parent directories if needed."""
        target_dir = os.path.dirname(target)
        if target_dir:
            os.makedirs(target_dir, exist_ok=True)
        shutil.copy2(source, target)

    def create_backup(self):
        """Create a new backup of the data file and rotate the list."""
        if not os.path.exists(self.data_path):
            return None

        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        backup_name = f"{os.path.basename(self.data_path)}.bak-{timestamp}"
        backup_path = os.path.join(os.path.dirname(self.data_path), backup_name)

        self._backup_file(self.data_path, backup_path)

        self._rotate(backup_path)
        return backup_path

    def _rotate(self, newest_backup):
        """Keep only the last N backups, deleting the oldest ones."""
        backups = self._list_backups()
        backups.append(newest_backup)
        backups.sort()

        excess = len(backups) - self.max_backups
        for old_backup in backups[:excess]:
            try:
                os.remove(old_backup)
            except OSError:
                pass

    def _list_backups(self):
        """Return a list of existing backup file paths."""
        backups = []
        if not os.path.isdir(os.path.dirname(self.data_path)):
            return backups

        for filename in os.listdir(os.path.dirname(self.data_path)):
            if filename.endswith(".bak-") and os.path.isfile(
                os.path.join(os.path.dirname(self.data_path), filename)
            ):
                backups.append(
                    os.path.join(os.path.dirname(self.data_path), filename)
                )
        return backups

    def list_backups(self):
        """Return a list of current backup file paths, sorted by name."""
        return sorted(self._list_backups())

    def prune(self):
        """Delete backups beyond the maximum allowed, keeping the newest."""
        backups = self._list_backups()
        backups.sort()

        excess = len(backups) - self.max_backups
        for old_backup in backups[:excess]:
            try:
                os.remove(old_backup)
            except OSError:
                pass

    def count_backups(self):
        """Return the current number of stored backups."""
        return len(self._list_backups())
