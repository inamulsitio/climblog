# === Stage 48: Настройки из окружения ===
# Project: ClimbLog
import os
from pathlib import Path

PROJECT_ENV_PREFIX = "CLIMBLOG"


def _join(prefix, *parts):
    return f"{prefix}_{'_'.join(parts).upper()}"


def load_settings():
    settings = {
        "DATA_DIR": os.environ.get(_join("DATA_DIR"), str(Path.home() / ".climblog" / "data")),
        "MAX_ATTEMPTS_PER_ROUTE": int(os.environ.get(_join("MAX_ATTEMPTS"), "100")),
        "DEFAULT_GRADE": os.environ.get(_join("DEFAULT_GRADE"), "5c"),
        "LOG_LEVEL": os.environ.get(_join("LOG_LEVEL"), "INFO"),
        "USE_LOCAL_STORAGE": os.environ.get(_join("USE_LOCAL_STORAGE"), "true").lower() == "true",
        "TIMEOUT_SECONDS": int(os.environ.get(_join("TIMEOUT_SECONDS"), "30")),
    }
    return settings


def get_env_bool(key):
    value = os.environ.get(_join(*key.split("_")))
    return value is not None and value.strip().lower() in ("1", "true", "yes", "y")


def get_env_int(key, default):
    value = os.environ.get(_join(*key.split("_")))
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


def get_env_str(key, default=None):
    value = os.environ.get(_join(*key.split("_")))
    return value if value is not None else default
