"""Transparent robust outlier baseline. Signals are never conclusions."""
from dataclasses import dataclass
from decimal import Decimal
from statistics import median


@dataclass(frozen=True)
class Flag:
    key: str
    value: Decimal
    deviation: Decimal
    reason: str = "REVIEW_ONLY"


def flag_outliers(rows: list[tuple[str, Decimal]], *, factor: Decimal = Decimal("3.5")) -> tuple[Flag, ...]:
    if factor <= 0:
        raise ValueError("Factor must be positive")
    if not rows:
        return ()
    keys = [k for k, _ in rows]
    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate record keys")
    if any(not isinstance(v, Decimal) or not v.is_finite() for _, v in rows):
        raise ValueError("Values must be finite Decimals")
    center = median(v for _, v in rows)
    mad = median(abs(v - center) for _, v in rows)
    flagged: list[Flag] = []
    for key, value in rows:
        deviation = abs(value - center)
        cutoff = factor * mad if mad else max(Decimal("1"), abs(center) * factor)
        if deviation > cutoff:
            flagged.append(Flag(key, value, deviation))
    return tuple(sorted(flagged, key=lambda f: (-f.deviation, f.key)))
