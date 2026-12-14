# === Stage 56: Подсказки команд ===
# Project: ClimbLog
"""
climblog.fuzzy_suggestions
Suggests possible corrections for typos in climb route names using difflib.

Standard library only. No external references.
"""

import difflib

__all__ = ["suggest_route_names", "FuzzyNameMatcher"]


class FuzzyNameMatcher:
    """Matches route names and returns likely corrections for typos."""

    def __init__(self, known_names):
        self.known_names = sorted(known_names, key=len, reverse=True)

    def find_closest(self, query, max_labeled_distance=0.6):
        """
        Return the best known name for a query.

        Raises NoCloseMatch if nothing is close enough.
        """
        query = self._normalize(query)
        best_match = None
        best_ratio = 0.0
        for name in self.known_names:
            ratio = difflib.SequenceMatcher(
                None, query, self._normalize(name)
            ).ratio()
            if ratio > best_ratio:
                best_ratio = ratio
                best_match = name
        if best_ratio >= max_labeled_distance:
            return best_match
        raise NoCloseMatch(query)

    def suggest_alternatives(self, query, top_n=3, max_ratio=0.6):
        """
        Return a list of up to top_n alternative names for a query,
        sorted by closeness and filtered by max_ratio.
        """
        query = self._normalize(query)
        scored = []
        for name in self.known_names:
            ratio = difflib.SequenceMatcher(
                None, query, self._normalize(name)
            ).ratio()
            if ratio >= max_ratio:
                scored.append((ratio, name))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [name for _, name in scored[:top_n]]

    def check_exact(self, query):
        """Return the query if it matches a known name exactly, else None."""
        return query if query in self.known_names else None

    @staticmethod
    def _normalize(name):
        return name.strip().lower()


class NoCloseMatch(Exception):
    """Raised when no route name is close enough to the query."""
