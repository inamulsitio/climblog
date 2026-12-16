# === Stage 61: Постраничная навигация ===
# Project: ClimbLog
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Page:
    title: str
    index: int
    total: int
    entries: List[str] = field(default_factory=list)


def clamp(value: int, low: int, high: int) -> int:
    return max(low, min(high, value))


class Paginator:
    def __init__(self, entries: List[str], per_page: int = 10) -> None:
        self.entries: List[str] = list(entries)
        self.per_page: int = max(1, int(per_page))
        self.total_pages: int = self._compute_pages()
        self.current: int = 0

    def _compute_pages(self) -> int:
        if not self.entries:
            return 0
        return (len(self.entries) + self.per_page - 1) // self.per_page

    def reset(self) -> None:
        self.current = 0

    def set_page(self, page: int) -> None:
        self.current = clamp(page, 0, max(0, self.total_pages - 1))

    def next_page(self) -> Optional[Page]:
        if self.current >= self.total_pages - 1:
            return None
        self.current += 1
        return self.build_page()

    def previous_page(self) -> Optional[Page]:
        if self.current <= 0:
            return None
        self.current -= 1
        return self.build_page()

    def has_next(self) -> bool:
        return self.current < self.total_pages - 1

    def has_previous(self) -> bool:
        return self.current > 0

    def build_page(self) -> Page:
        start = self.current * self.per_page
        end = start + self.per_page
        page_entries = self.entries[start:end]
        return Page(
            title=f"Page {self.current + 1}",
            index=self.current + 1,
            total=self.total_pages,
            entries=page_entries,
        )


def render_page(page: Page) -> str:
    lines: List[str] = []
    lines.append(f"{page.title}  ({page.index} / {page.total})")
    for entry in page.entries:
        lines.append(f"  - {entry}")
    return "\n".join(lines)
