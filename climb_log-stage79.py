# === Stage 79: Версия и список изменений ===
# Project: ClimbLog
VERSION = "1.0.0"

CHANGES = [
    {
        "version": "1.0.0",
        "date": "2024-05-01",
        "changes": [
            "Initial release of ClimbLog",
            "Added Route entity with name, category, length, and date",
            "Added Attempt entity to track climbing attempts",
            "Added belayer entity for safety partner management",
        ],
    },
]


def print_project_changes():
    print(f"ClimbLog version {VERSION}")
    print("Project changes:")
    for change in CHANGES:
        print(f"  {change['version']} ({change['date']}):")
        for item in change["changes"]:
            print(f"    - {item}")
    print("End of changes.")


if __name__ == "__main__":
    print_project_changes()
