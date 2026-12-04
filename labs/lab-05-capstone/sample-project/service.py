"""Report-building functions for the capstone exercise."""

from typing import Iterable


def build_report(rows: Iterable[dict[str, object]]) -> str:
    """Return a stable text report from row dictionaries."""
    items = list(rows)
    total = sum(int(row["value"]) for row in items)
    names = ", ".join(str(row["name"]) for row in items)
    return f"Items: {names}\nTotal: {total}"
