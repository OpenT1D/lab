"""Research diagnostics for the frozen OT-068 replication, in minutes and pmol."""

import math
from functools import lru_cache
from itertools import pairwise

from experiments.observation_analysis import analysis, estimator, fixtures

NOMINAL, VOLUME, PERIPHERAL = fixtures.analysis_settings()["variants"]
END = 120
CHECK = 150


@lru_cache(maxsize=1)
def _transition():
    """First row of exp(A h) under nominal two-pool kinetics."""
    a, b, d = (NOMINAL[f"k{i}_per_min"] for i in (1, 2, 3))
    gap = math.sqrt((a + b + d) ** 2 - 4 * b * d)
    slow, fast = (a + b + d - gap) / 2, (a + b + d + gap) / 2
    low, high = (math.exp(-rate * (CHECK - END)) for rate in (slow, fast))
    return ((b - slow) * low + (fast - b) * high) / gap, b * (low - high) / gap


def _center(first, mass):
    if mass > 0 and 0 <= first <= END * mass:
        return first / mass
    return None


def moments(times, values, nominal_fit):
    """Nominal excess moments from the same linear interpolant as OT-054.

    Return the concentration centroid, the signed input centroid and a
    prediction in pmol/L. The observed minute-150 value never enters here.
    """
    if nominal_fit["status"] != "completed":
        return None, None, None
    volume = NOMINAL["volume_l"]
    a, b, d = (NOMINAL[f"k{i}_per_min"] for i in (1, 2, 3))
    x = [volume * (c - values[0]) for c in values]
    area = estimator.trapezoid(times, x)
    first = math.fsum(
        (right - left) * ((2 * left + right) * u + (left + 2 * right) * v) / 6
        for (left, right), (u, v) in zip(pairwise(times), pairwise(x), strict=True)
    )
    y = nominal_fit["final_peripheral_pmol"] - nominal_fit["initial_peripheral_pmol"]
    terminal = x[-1] + y
    mass = terminal + d * area
    expected = nominal_fit["total_pmol"] - END * nominal_fit["basal_equilibrium_reference_pmol_min"]
    if abs(mass - expected) > 1e-8 * max(1, abs(expected)):
        raise ArithmeticError("Excess mass identity failed")
    moment = END * terminal - (1 + a / b) * area + y / b + d * first
    h1, h2 = _transition()
    predicted = values[0] + (h1 * x[-1] + h2 * y) / volume
    return _center(first, area), _center(moment, mass), predicted


def visit(times, values):
    """One retained synthetic vector in pmol/L, including both endpoints."""
    if any(not math.isfinite(c) or c < 20 for c in values):
        return [None] * 6
    fits = [estimator.estimate(times, values, v) for v in (NOMINAL, VOLUME, PERIPHERAL)]
    amounts = [fit["total_pmol"] if fit["status"] == "completed" else None for fit in fits]
    return [*amounts, *moments(times, values, fits[0])]


def contrast(before, after, late):
    """Three amount changes, two timing changes and a follow-up residual."""
    differences = [
        b - a if a is not None and b is not None else None
        for a, b in zip(before[:5], after[:5], strict=True)
    ]
    residual = None
    if after[5] is not None and math.isfinite(late) and late >= 20:
        residual = late - after[5]
    return [*differences, residual]


def classify(records):
    """One point followed by all 128 paired draws. Keep failures in the roster."""
    if len(records) != 129 or any(len(row) != 6 for row in records):
        raise ValueError("Expected 129 complete records of six fields")
    signs = []
    for point, *draws in zip(*records, strict=True):
        if point is None or None in draws:
            signs.append("failed")
        else:
            bounds = [analysis.quantile(draws, p) for p in (0.025, 0.975)]
            signs.append(analysis.direction(bounds))
    levels = set(signs[:3])
    amount = "failed" if "failed" in levels else signs[0] if len(levels) == 1 else "dependent"
    return dict(amount=amount, proxy=signs[3], corrected=signs[4], residual=signs[5])
