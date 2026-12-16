# === Stage 60: Пошаговый ввод ===
# Project: ClimbLog
from datetime import date


def prompt_yes_no(question, default="y"):
    """Ask a yes/no question and return True or False."""
    if default is None:
        suffix = ""
    elif default:
        suffix = " (Y/n) "
    else:
        suffix = " (y/N) "
    while True:
        reply = input(question + suffix).strip().lower()
        if reply in ("", default):
            return default
        if reply in ("y", "yes"):
            return True
        if reply in ("n", "no"):
            return False
        print("Please answer 'y' or 'n'.")


def prompt_nonempty(question):
    """Prompt until the user enters a non-empty string."""
    while True:
        value = input(question).strip()
        if value:
            return value
        print("This field cannot be empty.")


def prompt_float(question, low=None, high=None):
    """Prompt for a float, optionally within an inclusive range."""
    while True:
        text = input(question).strip()
        try:
            value = float(text)
        except ValueError:
            print("Please enter a number.")
            continue
        if low is not None and value < low:
            print(f"Value must be at least {low}.")
            continue
        if high is not None and value > high:
            print(f"Value must be at most {high}.")
            continue
        return value


def prompt_date(question):
    """Prompt for a date in YYYY-MM-DD format."""
    while True:
        text = input(question).strip()
        try:
            return date.fromisoformat(text)
        except ValueError:
            print("Use the format YYYY-MM-DD, e.g. 2024-06-01.")


def prompt_choice(question, options):
    """Prompt until the user selects one of the given options."""
    while True:
        print(question)
        for index, option in enumerate(options, start=1):
            print(f"  {index}. {option}")
        text = input("> ").strip()
        if text.isdigit() and 1 <= int(text) <= len(options):
            return options[int(text) - 1]
        print("Please enter the number of a valid option.")


def add_route():
    """Interactively collect route data and return a route dictionary."""
    print("=== New Route ===")
    name = prompt_nonempty("Route name: ")
    category = prompt_choice("Category:", ["Easy", "Moderate", "Hard", "Extreme"])
    length = prompt_float("Length (meters): ", low=1.0)
    start_date = prompt_date("First ascent date (YYYY-MM-DD): ")

    route = {
        "name": name,
        "category": category,
        "length": length,
        "first_ascent": start_date,
        "attempts": [],
    }
    print(f"\nRoute '{name}' recorded successfully.")
    return route
