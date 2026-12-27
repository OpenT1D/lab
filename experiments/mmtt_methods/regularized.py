"""OT-068A first-difference inverse on 120 one-minute blocks."""

import math
from functools import lru_cache

from experiments.observation_analysis import estimator
from experiments.observation_analysis.observations import number

VERSION = "ot068b-anchored-first-difference/1"
GRID = tuple(10.0**k for k in range(-8, 9))


def _dot(a, b):
    return math.fsum(x * y for x, y in zip(a, b, strict=True))


@lru_cache(maxsize=256)
def _design(times, k1, k2, k3, f, penalty):
    # The central impulse response is a mixture of two decaying exponentials.
    s = k1 + k2 + k3
    gap = math.hypot(k1 + k3 - k2, 2 * math.sqrt(k1 * k2))
    fast = (s + gap) / 2
    slow = k2 * k3 / fast
    w = (k2 - slow) / gap

    def integral(t):
        if t <= 0:
            return 0.0
        return -w * math.expm1(-slow * t) / slow - (1 - w) * math.expm1(-fast * t) / fast

    # Deviation from equilibrium is initially entirely peripheral.
    g = [1 + (f - 1) * k1 * (math.exp(-slow * t) - math.exp(-fast * t)) / gap for t in times]
    # K = H D^-1. A unit jump at j persists for the rest of the window.
    rows = [[integral(t - j) for j in range(120)] for t in times]
    lower = []
    for i, row in enumerate(rows):
        line = []
        for j in range(i + 1):
            cov = 4 * ((i == j) + g[i] * g[j]) + (1 - g[i]) * (1 - g[j])
            value = _dot(row, rows[j]) + penalty * cov
            if j < i:
                line.append((value - _dot(line, lower[j][:j])) / lower[j][j])
            else:
                line.append(math.sqrt(value - _dot(line, line)))
        lower.append(line)
    return g, rows, lower


def estimate(times, concentrations, variant, penalty):
    """Fit one retained visit, with C in pmol/L and a frozen development penalty."""
    estimator.validate_variant(variant)
    number(penalty, "penalty", strict=True)
    if penalty not in GRID:
        raise ValueError("Penalty outside OT-068A grid")
    if not 2 <= len(times) <= 6 or len(times) != len(concentrations):
        raise ValueError("Expected two to six paired readings")
    for t, c in zip(times, concentrations, strict=True):
        number(t, "minute")
        number(c, "C-peptide")
    if times[0] != 0 or times[-1] != 120 or any(a >= b for a, b in zip(times, times[1:])):
        raise ValueError("Require increasing measured minutes from 0 to 120")
    v = variant["volume_l"]
    k3 = variant["k3_per_min"]
    g, rows, L = _design(
        tuple(times[1:]),
        variant["k1_per_min"],
        variant["k2_per_min"],
        k3,
        variant["initial_peripheral_factor"],
        penalty,
    )
    z = [c - a * concentrations[0] for c, a in zip(concentrations[1:], g, strict=True)]
    # Solve (K K^T + lambda R) alpha = z by Cholesky, then Du = K^T alpha.
    alpha = []
    for i, row in enumerate(L):
        alpha.append((z[i] - _dot(row[:i], alpha)) / row[i])
    for i in reversed(range(len(alpha))):
        tail = math.fsum(L[j][i] * alpha[j] for j in range(i + 1, len(alpha)))
        alpha[i] = (alpha[i] - tail) / L[i][i]
    jumps = [_dot(col, alpha) for col in zip(*rows, strict=True)]
    rates = []
    u = 0.0
    for jump in jumps:
        u += jump
        rates.append(v * (k3 * concentrations[0] + u))
    residuals = [_dot(row, jumps) - target for row, target in zip(rows, z, strict=True)]
    total = math.fsum(rates)
    if not all(map(math.isfinite, [total, *rates, *residuals])):
        raise ValueError("Nonfinite reconstruction")
    return {
        "method": VERSION,
        "penalty": penalty,
        "total_pmol": total,
        "rates_pmol_min": rates,
        "minimum_rate_pmol_min": min(rates),
        "residuals_pmol_l": residuals,
        "status": "completed" if min(rates) >= -estimator.RATE_TOLERANCE else "boundary_failed",
    }
