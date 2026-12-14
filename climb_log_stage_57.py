# === Stage 57: Справка по командам ===
# Project: ClimbLog
HELP_ENTRIES = [
    ("add", "Add a new climb attempt to a route.",
     "climblog add --route 'Cyclone' --grade 5.10a --date 2024-01-15 --result onsight"),
    ("list", "List routes, attempts, or climbers with filters.",
     "climblog list routes --category sport\nclimblog list attempts --route 'Cyclone'"),
    ("routes", "Create or edit a route record.",
     "climblog routes add 'Cyclone' sport 18 2024-01-15"),
    ("grades", "Lookup or convert climbing grades.",
     "climblog grades convert 5.10a\nclimblog grades lookup '5.10a'"),
    ("gear", "Manage your gear rack and protectors.",
     "climblog gear add 'Web Pro' 'C3' 7a\nclimblog gear list"),
    ("stats", "Show climbing statistics and progress.",
     "climblog stats --route 'Cyclone'"),
    ("export", "Export your log to JSON or CSV.",
     "climblog export --format json > log.json"),
    ("init", "Initialize a new ClimbLog database.",
     "climblog init mylog.db"),
    ("config", "View or set configuration options.",
     "climblog config set db mylog.db"),
    ("help", "Show help for a command or list all commands.",
     "climblog help add\nclimblog help"),
]


def format_help(command=None):
    """Return a help string for a specific command or the full list."""
    if command is None:
        header = "ClimbLog commands:"
        rows = [f"  {name:<12} {description}" for name, description, _ in HELP_ENTRIES]
        return header + "\n" + "\n".join(rows)
    for name, description, example in HELP_ENTRIES:
        if name == command:
            return (f"Usage: {name}\n{description}\nExample:\n{example}")
    return f"Unknown command: {command}"


def print_help(command=None):
    print(format_help(command))
