# === Stage 49: Журнал действий ===
# Project: ClimbLog
import logging
from datetime import datetime


def configure_climb_logger(name="climblog", level=logging.INFO,
                          log_file=None, log_dir=None):
    """Configure and return a dedicated logger for the climbing app.

    Args:
        name: Base name for the logger hierarchy.
        level: Numeric logging level to enable.
        log_file: Optional file path to write records to.
        log_dir: Optional directory; created if it does not exist.

    Returns:
        The configured logging.Logger instance.
    """
    if log_dir:
        logging.basicConfig(
            level=level,
            format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        logger = logging.getLogger(name)
        logger.setLevel(level)

        if log_file:
            path = log_dir + "/" + log_file if log_dir else log_file
            try:
                file_handler = logging.FileHandler(path)
                file_handler.setFormatter(logging.Formatter(
                    "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S"))
                logger.addHandler(file_handler)
            except OSError as err:
                print(f"Could not open log file {path!r}: {err}")

        return logger


def log_climb_attempt(logger, route_name, category, length, date,
                      success, notes=""):
    """Record a single climbing attempt using the given logger.

    Args:
        logger: A configured logging.Logger instance.
        route_name: Name of the route climbed.
        category: Difficulty category of the route.
        length: Length of the route in metres.
        date: Date of the attempt as a string, e.g. "2024-05-17".
        success: Boolean indicating whether the route was completed.
        notes: Free-text notes about the attempt.
    """
    result = "success" if success else "failure"
    logger.info("Climbing attempt on %s (%s, %.1f m) on %s: %s",
                route_name, category, length, date, result)
    if notes:
        logger.debug("Notes for %s: %s", route_name, notes)


def log_insurance_event(logger, climber_name, event, cost=0.0):
    """Log an insurance-related event such as an equipment repair.

    Args:
        logger: A configured logging.Logger instance.
        climber_name: Name of the climber the event concerns.
        event: Short description of the event.
        cost: Monetary cost associated with the event.
    """
    logger.warning("Insurance event for %s: %s (cost %.2f)",
                   climber_name, event, cost)
