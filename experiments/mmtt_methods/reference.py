"""Independent, analytic OT-068A development inputs. Times in minutes."""

from decimal import Context, localcontext
from decimal import Decimal as D
from functools import lru_cache

from experiments.observation_analysis import analysis, fixtures
from experiments.observation_analysis.observations import identifier

FOLLOWUPS = ("repeat", "shift", "down-small", "up-small", "down-large", "up-large")
CONDITIONS = ("matched", "clearance", "drift", "jitter", "omit", "sparse", "noise")
TIMES = (0, 15, 30, 60, 90, 120)


@lru_cache(maxsize=128)
def _trace(peak, center, clearance, times):
    """Sum exact ramp responses from equilibrium in whole-body pmol."""
    with localcontext(Context(prec=50)):
        k1, k2, k3 = D(".037"), D(".031"), D(".052") * clearance
        total = k1 + k2 + k3
        gap = (total**2 - 4 * k2 * k3).sqrt()
        slow, fast = (total - gap) / 2, (total + gap) / 2
        weight = (k2 - slow) / gap

        def ramp(t):
            if t <= 0:
                return D(0)

            def component(rate):
                return ((-rate * t).exp() - 1 + rate * t) / rate**2

            return weight * component(slow) + (1 - weight) * component(fast)

        return tuple(
            (
                D(70) / k3
                + peak / 20 * (ramp(t - center + 20) - 2 * ramp(t - center) + ramp(t - center - 20))
            )
            / D("4.585")
            for t in times
        )


def development(person, followup, condition="matched", *, noisy=True):
    """Return package, CSV bytes and separate exact visit totals in pmol."""
    with localcontext(Context(prec=50)):
        return _development(person, followup, condition, noisy)


def _development(person, followup, condition, noisy):
    identifier(person, "pair ID")
    if condition not in CONDITIONS or followup not in FOLLOWUPS or type(noisy) is not bool:
        raise ValueError("Unknown development design")
    package = fixtures.package()
    package["participants"][0]["id"] = person
    package["provenance"] = "Invented OT-068B development pair"
    shared = analysis.gaussian(6801, person, 0, "shared") if noisy else 0
    rows, truth = [], {}
    for visit in ("before", "after"):
        after = visit == "after"
        scale = ("1", "1", ".95", "1.05", ".5", "1.5")[FOLLOWUPS.index(followup)] if after else "1"
        peak = D(56) * D(scale)
        center = 90 if after and followup == "shift" else 30
        truth[visit] = 120 * 70 + peak * 20
        times = {"omit": (0, 30, 60, 90, 120), "sparse": (0, 60, 120)}.get(condition, TIMES)
        if after and condition == "jitter":
            times = (0, 16, 29, 62, 88, 120)
        clearance = D("1.2") if after and condition == "clearance" else D(1)
        trace = _trace(peak, center, clearance, times)
        for t, value in zip(times, trace, strict=True):
            cp = float(value) * (1.05 if after and condition == "drift" else 1)
            if noisy:
                sd = 4 if condition == "noise" else 2
                cp += shared + sd * analysis.gaussian(6801, person, 0, visit, float(t))
            rows.append([person, visit, "meal-01", t, 5.5, "observed", cp / 1000, "observed"])
    return package, fixtures.csv_bytes(rows), truth
