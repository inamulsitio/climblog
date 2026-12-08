# === Stage 47: Настройки приложения ===
# Project: ClimbLog
DEFAULT_SETTINGS = {
    "units": {
        "length_unit": "m",
        "grade_system": "UIAA",
    },
    "privacy": {
        "share_routes": False,
        "public_journal": False,
    },
    "display": {
        "date_format": "%Y-%m-%d",
        "sort_by": "date",
        "theme": "light",
    },
}

VALID_LENGTH_UNITS = {"m", "ft"}
VALID_GRADE_SYSTEMS = {"UIAA", "YDS", "French", "Vermin"}
VALID_DATE_FORMATS = {"%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y"}
VALID_SORT_KEYS = {"date", "grade", "length", "name"}
VALID_THEMES = {"light", "dark"}


def validate_settings(settings):
    cleaned = dict(settings)

    units = cleaned.get("units", DEFAULT_SETTINGS["units"])
    if units.get("length_unit") not in VALID_LENGTH_UNITS:
        units["length_unit"] = DEFAULT_SETTINGS["units"]["length_unit"]
    if units.get("grade_system") not in VALID_GRADE_SYSTEMS:
        units["grade_system"] = DEFAULT_SETTINGS["units"]["grade_system"]
    cleaned["units"] = units

    privacy = cleaned.get("privacy", DEFAULT_SETTINGS["privacy"])
    if not isinstance(privacy.get("share_routes"), bool):
        privacy["share_routes"] = DEFAULT_SETTINGS["privacy"]["share_routes"]
    if not isinstance(privacy.get("public_journal"), bool):
        privacy["public_journal"] = DEFAULT_SETTINGS["privacy"]["public_journal"]
    cleaned["privacy"] = privacy

    display = cleaned.get("display", DEFAULT_SETTINGS["display"])
    if display.get("date_format") not in VALID_DATE_FORMATS:
        display["date_format"] = DEFAULT_SETTINGS["display"]["date_format"]
    if display.get("sort_by") not in VALID_SORT_KEYS:
        display["sort_by"] = DEFAULT_SETTINGS["display"]["sort_by"]
    if display.get("theme") not in VALID_THEMES:
        display["theme"] = DEFAULT_SETTINGS["display"]["theme"]
    cleaned["display"] = display

    return cleaned


def get_settings():
    return validate_settings(DEFAULT_SETTINGS)


def save_settings(settings, path="settings.json"):
    import json
    with open(path, "w", encoding="utf-8") as out:
        json.dump(settings, out, indent=2)
    return path


def load_settings(path="settings.json"):
    import json
    try:
        with open(path, "r", encoding="utf-8") as source:
            data = json.load(source)
        return validate_settings(data)
    except (OSError, ValueError):
        return DEFAULT_SETTINGS
