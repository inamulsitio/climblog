# === Stage 46: Цветной вывод ===
# Project: ClimbLog
import os
import sys


def _ansi_enabled() -> bool:
    return os.environ.get("NO_COLOR") is None and sys.stdout.isatty()


ENABLE_COLOR = _ansi_enabled()


def _wrap(code: str) -> str:
    if not ENABLE_COLOR:
        return code
    return f"\033[{code}m"


def color(text: str, code: str) -> str:
    return _wrap(code) + text + _wrap("0")


RESET = color("0", "0")
BOLD = color("1", "1")
DIM = color("2", "2")
UNDERLINE = color("4", "4")
BLACK = color("30", "30")
RED = color("31", "31")
GREEN = color("32", "32")
YELLOW = color("33", "33")
BLUE = color("34", "34")
MAGENTA = color("35", "35")
CYAN = color("36", "36")
WHITE = color("37", "37")
DEFAULT_BG = color("49", "49")
BLACK_BG = color("40", "40")
RED_BG = color("41", "41")
YELLOW_BG = color("43", "43")
CYAN_BG = color("46", "46")
