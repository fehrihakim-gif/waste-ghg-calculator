"""Read and check waste composition from an input row."""

import warnings

from .factors import WASTE_TYPES


def read_composition(row, label=""):
    """Return a dict of waste fractions that sum to 1.

    Values can be fractions (0.45) or percentages (45). Blank cells count as 0.
    If the values do not add up to 1 (or 100), they are rescaled and a warning
    is shown.
    """
    values = {}
    for waste_type in WASTE_TYPES:
        raw = str(row.get(waste_type, "") or "").strip()
        values[waste_type] = float(raw) if raw else 0.0

    total = sum(values.values())
    if total <= 0:
        raise ValueError(f"{label}: waste composition is empty")

    if total > 1.5:  # percentages were entered
        values = {k: v / 100.0 for k, v in values.items()}
        total = total / 100.0

    if abs(total - 1.0) > 0.01:
        warnings.warn(
            f"{label}: composition adds up to {total:.3f}, rescaled to 1.0",
            stacklevel=2,
        )
    return {k: v / total for k, v in values.items()}
