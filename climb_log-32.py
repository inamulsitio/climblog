# === Stage 32: Взвешенный рейтинг ===
# Project: ClimbLog
from __future__ import annotations


class RouteDifficulty:
    """A single difficulty value for a route.

    A route can be graded on several systems (e.g. sport, trad, boulder).
    Each grade is stored as a :class:`RouteDifficulty` with the system name,
    the numeric value and an optional human-readable label.
    """

    __slots__ = ("system", "value", "label")

    def __init__(self, system: str, value: float, label: str | None = None) -> None:
        if system is None or system.strip() == "":
            raise ValueError("system must be a non-empty string")
        if not isinstance(value, (int, float)) or value != value:
            raise ValueError("value must be a finite number")
        self.system = system.strip()
        self.value = float(value)
        self.label = label

    def __repr__(self) -> str:
        if self.label:
            return f"RouteDifficulty({self.system!r}, {self.value!r}, {self.label!r})"
        return f"RouteDifficulty({self.system!r}, {self.value!r})"

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, RouteDifficulty)
            and self.system == other.system
            and self.value == other.value
        )

    def __hash__(self) -> int:
        return hash((self.system, self.value))


class GradeWeights:
    """Weights for the individual difficulty components of a route rating.

    The weights are normalised automatically, so the caller only needs to
    supply relative importance. A missing weight is treated as ``0`` and does
    not affect the normalisation.
    """

    COMPONENTS = ("sport", "trad", "boulder", "aid")

    def __init__(self, **weights: float) -> None:
        provided = {k: v for k, v in weights.items() if k in self.COMPONENTS}
        if not provided:
            raise ValueError("at least one component weight must be provided")
        raw = {k: v for k, v in provided.items() if v != 0}
        total = sum(raw.values()) or 1.0
        self.weights = {k: v / total for k, v in provided.items()}

    def effective_components(self) -> list[str]:
        return [c for c in self.COMPONENTS if self.weights[c] > 0]


def weighted_route_grade(difficulties: dict[str, float], weights: GradeWeights) -> float:
    """Compute a weighted rating for a route.

    Parameters
    ----------
    difficulties:
        Mapping of component name to the route's numeric value on that system.
    weights:
        A :class:`GradeWeights` instance describing the relative importance of
        each component.

    Returns
    -------
    float
        The weighted average of the supplied difficulties. Unknown components
        are ignored and components with no weight contribute ``0``.
    """
    components = weights.effective_components()
    if not components:
        raise ValueError("no effective components to combine")

    selected = {c: difficulties.get(c, 0.0) for c in components}
    numerator = sum(weights.weights[c] * selected[c] for c in components)
    return numerator / sum(weights.weights[c] for c in components)


DEFAULT_WEIGHTS = GradeWeights(sport=0.5, trad=0.3, boulder=0.2)
