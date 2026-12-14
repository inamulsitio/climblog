# === Stage 58: Алиасы команд ===
# Project: ClimbLog
# commands.py — team aliases and user abbreviations for ClimbLog
# Stage 58: implement command aliases and user-defined short forms.

ALIASES = {
    "cl": "climb",
    "add": "add_route",
    "rm": "remove_route",
    "ls": "list_routes",
    "show": "show_route",
    "at": "add_attempt",
    "up": "update_attempt",
    "del": "delete_attempt",
    "ins": "insert_attempt",
    "get": "get_route",
    "upd": "update_route",
    "rem": "remove_attempt",
    "info": "route_info",
    "stat": "statistics",
    "help": "show_help",
    "quit": "exit",
    "exit": "exit",
}


def expand_alias(text):
    """Return a normalized command string with known aliases expanded."""
    return ALIASES.get(text.strip().lower(), text)


class AliasError(Exception):
    """Raised when an unknown alias is supplied."""
    pass


class UserAbbreviation:
    def __init__(self, short, long):
        self.short = short
        self.long = long

    def expand(self, text):
        return self.long if self.short in text else text


class UserAbbreviations:
    def __init__(self):
        self._map = {}

    def add(self, short, long):
        if not short or not long:
            raise ValueError("alias and target must be non-empty")
        if short in self._map:
            raise ValueError(f"duplicate abbreviation: {short!r}")
        self._map[short] = UserAbbreviation(short, long)

    def remove(self, short):
        return self._map.pop(short, None)

    def expand(self, text):
        for short, entry in self._map.items():
            text = entry.expand(text)
        return text

    def clear(self):
        self._map.clear()

    def __contains__(self, short):
        return short in self._map

    def __len__(self):
        return len(self._map)


class CommandRegistry:
    def __init__(self, aliases=None, user_abbrev=None):
        self.aliases = aliases if aliases is not None else ALIASES
        self.user_abbrev = user_abbrev if user_abbrev is not None else UserAbbreviations()

    def resolve(self, raw):
        expanded = self.user_abbrev.expand(raw)
        normalized = expand_alias(expanded)
        if normalized.lower() in self.aliases:
            return self.aliases[normalized.lower()]
        return normalized

    def add_user_abbrev(self, short, long):
        self.user_abbrev.add(short, long)

    def remove_user_abbrev(self, short):
        return self.user_abbrev.remove(short)

    def list_user_abbrevs(self):
        return sorted(self.user_abbrev._map.items())

    def reset_user_abbrevs(self):
        self.user_abbrev.clear()
