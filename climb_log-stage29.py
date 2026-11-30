# === Stage 29: Сравнение периодов ===
# Project: ClimbLog
from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class Period:
    """A named time window (e.g. a month or season) for comparing activity."""
    name: str
    start: str
    end: str


@dataclass
class PeriodReport:
    """Aggregated indicators for a single period."""
    period: Period
    routes: int
    attempts: int
    successful: int
    success_rate: float
    average_length: float


def build_period_report(records: List[dict], period: Period) -> PeriodReport:
    """Summarize climb records that fall inside a given period.

    Each record is expected to contain 'route_name', 'category', 'length_m',
    'date' (YYYY-MM-DD), and optionally 'success' (boolean).
    """
    selected = [
        r
        for r in records
        if period.start <= r["date"] <= period.end
    ]

    attempts = len(selected)
    successful = sum(1 for r in selected if r.get("success"))
    total_length = sum(float(r["length_m"]) for r in selected)

    return PeriodReport(
        period=period,
        routes=len({r["route_name"] for r in selected}),
        attempts=attempts,
        successful=successful,
        success_rate=(successful / attempts) if attempts else 0.0,
        average_length=(total_length / attempts) if attempts else 0.0,
    )


def compare_periods(
    records: List[dict], periods: List[Period]
) -> Dict[str, Dict[str, float]]:
    """Compare periods by key indicators and rank them.

    Returns a mapping from period name to a dict of normalized indicators,
    sorted by success rate from highest to lowest.
    """
    reports = [build_period_report(records, p) for p in periods]
    reports = [r for r in reports if r.attempts > 0]

    if not reports:
        return {}

    best_rate = max(r.success_rate for r in reports)
    best_len = max(r.average_length for r in reports)

    comparison = {}
    for report in sorted(reports, key=lambda r: r.success_rate, reverse=True):
        comparison[report.period.name] = {
            "success_rate": round(report.success_rate, 2),
            "average_length": round(report.average_length, 2),
            "normalized_success": round(report.success_rate / best_rate, 2),
            "normalized_length": round(report.average_length / best_len, 2),
        }

    return comparison


def best_period(records: List[dict], periods: List[Period]) -> str:
    """Return the name of the period with the highest success rate."""
    comparison = compare_periods(records, periods)
    if not comparison:
        return ""
    return max(comparison, key=comparison.get)
