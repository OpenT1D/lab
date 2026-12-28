"""Independent OT-068B arithmetic, controls and development-only replay."""

import math
import unittest
from decimal import Inexact, localcontext
from unittest.mock import patch

from experiments.mmtt_methods import paired, reference, regularized
from experiments.observation_analysis import analysis, estimator, fixtures

VARIANTS = fixtures.analysis_settings()["variants"]


def integrate(rate, initial, subdivisions=16, k3=0.052, f=1):
    """RK4 on amounts and cumulative elimination. Split at every minute."""
    x = initial * 4.585
    state = (x, x * 0.037 / 0.031 * f, 0)
    out = [state]
    dt = 1 / subdivisions
    for minute in range(120):

        def step(y, offset):
            a, b, _ = y
            return (
                rate(minute, offset) - (0.037 + k3) * a + 0.031 * b,
                0.037 * a - 0.031 * b,
                k3 * a,
            )

        def advance(s, n):
            return tuple(v + n * dt * d for v, d in zip(state, s, strict=True))

        for i in range(subdivisions):
            t = i * dt
            k = step(state, t)
            second = step(advance(k, 0.5), t + dt / 2)
            m = step(advance(second, 0.5), t + dt / 2)
            n = step(advance(m, 1), t + dt)
            state = advance(
                [(a + 2 * b + 2 * c + d) / 6 for a, b, c, d in zip(k, second, m, n, strict=True)], 1
            )
        out.append(state)
    return out


def qr(times, cp, f, penalty):
    """Whiten sequentially, then insert observations into the penalty via Givens QR."""
    # Direct one-minute pulse and initial imbalance responses by ODE integration.
    pulse = integrate(lambda j, t: 4.585 if j == 0 else 0, 0)
    basal = integrate(lambda j, t: 4.585 * 0.052, 1, f=f)
    g = [basal[t][0] / 4.585 for t in times[1:]]
    lower = []
    rows = []
    for i, t in enumerate(times[1:]):
        row = [pulse[t - j][0] / 4.585 if j < t else 0 for j in range(120)]
        row.append(cp[i + 1] - g[i] * cp[0])
        line = []
        for j in range(i + 1):
            cov = 4 * (int(i == j) + g[i] * g[j]) + (1 - g[i]) * (1 - g[j])
            r = cov - sum(
                x * y for x, y in zip(line, line if i == j else lower[j][:j], strict=True)
            )
            if i == j:
                line.append(math.sqrt(r))
            else:
                line.append(r / lower[j][j])
                row = [v - line[-1] * w for v, w in zip(row, rows[j], strict=True)]
        lower.append(line)
        rows.append([v / line[-1] for v in row])
    upper = [[0.0] * 121 for _ in range(120)]
    for i in range(120):
        upper[i][i] = math.sqrt(penalty)
        if i:
            upper[i][i - 1] = -math.sqrt(penalty)
    # First triangularize the lower bidiagonal penalty.
    for i in range(119 + len(rows)):
        row = upper[i + 1] if i < 119 else rows[i - 119]
        for j in [i] if i < 119 else range(120):
            a = upper[j]
            length = math.hypot(a[j], row[j])
            c, s = a[j] / length, row[j] / length
            for k in range(j, 121):
                a[k], row[k] = c * a[k] + s * row[k], c * row[k] - s * a[k]
    u = [0.0] * 120
    for i in reversed(range(120)):
        u[i] = (upper[i][-1] - sum(upper[i][j] * u[j] for j in range(i + 1, 120))) / upper[i][i]
    return [4.585 * (0.052 * cp[0] + x) for x in u]


class MethodTests(unittest.TestCase):
    def close(self, x, y, tol=1e-8):
        self.assertAlmostEqual(x, y, delta=tol * max(1, abs(y)))

    def test_reference(self):
        for follow, peak in zip(reference.FOLLOWUPS, [56, 56, 53.2, 58.8, 28, 84], strict=True):
            for condition in reference.CONDITIONS:
                p, r, truth = reference.development("r", follow, condition, noisy=False)
                data = analysis.parse_csv(r, p)
                self.assertTrue(data["valid"])
                self.assertEqual(truth["before"], 9520)
                self.close(float(truth["after"]), 8400 + peak * 20)
                ref = analysis.reference(data["visits"][1])
                times = ref["times_min"]
                self.assertEqual(
                    times,
                    {
                        "omit": [0, 30, 60, 90, 120],
                        "sparse": [0, 60, 120],
                        "jitter": [0, 16, 29, 62, 88, 120],
                    }.get(condition, list(reference.TIMES)),
                )
                if condition in ("matched", "clearance", "jitter", "drift"):
                    k = 0.052 * (1.2 if condition == "clearance" else 1)
                    center = 90 if follow == "shift" else 30

                    def q(j, t):
                        return 70 + peak * max(0, 1 - abs(j + t - center) / 20)

                    coarse, fine = [integrate(q, 70 / k / 4.585, n, k) for n in (8, 16)]
                    for t, v in zip(times, ref["cpeptide_pmol_l"], strict=True):
                        self.close(coarse[int(t)][0], fine[int(t)][0], 1e-9)
                        self.close(
                            v, fine[int(t)][0] / 4.585 * (1.05 if condition == "drift" else 1)
                        )

    def test_solver(self):
        times = [0, 16, 29, 62, 88, 120]
        cp = [300, 320, 405, 360, 330, 310]
        for variant in (VARIANTS[0], VARIANTS[2]):
            f = variant["initial_peripheral_factor"]
            for penalty in (1e-8, 10, 1e8):
                fit = regularized.estimate(times, cp, variant, penalty)
                rates = fit["rates_pmol_min"]
                for x, y in zip(rates, qr(times, cp, f, penalty), strict=True):
                    self.close(x, y)
                trajectory = integrate(lambda j, t: rates[j], cp[0], f=f)
                self.close(fit["total_pmol"], sum(trajectory[-1]) - sum(trajectory[0]))
                for i, t in enumerate(times[1:]):
                    self.close(fit["residuals_pmol_l"][i], trajectory[t][0] / 4.585 - cp[i + 1])

    def test_identical(self):
        c = 54 / 0.052 / 4.585
        times = reference.TIMES
        # Derive the cancelling ratio independently from sampled pulse responses.
        pulse = integrate(lambda j, t: 1 if j == 0 else 0, 0, 32)
        ratio = pulse[2][0] / pulse[1][0]
        self.assertTrue(0 < ratio < 1)
        for sign in (-1, 1):
            rates = [54] * 118 + [54 + sign * 4.585, 54 - sign * 4.585 * ratio]
            states = integrate(lambda j, t: rates[j], c, 32)
            for t in times:
                self.close(states[t][0] / 4.585, c)
            self.close(sum(rates) - 54 * 120, sign * 0.3854923095156252)
        p = fixtures.package()
        raw = fixtures.csv_bytes(
            [
                ["invented-01", v, "meal-01", t, 5.5, "observed", c / 1000, "observed"]
                for v in ("before", "after")
                for t in times
            ]
        )
        result = paired.compare(p, raw, 10)
        person = result["baseline"]["people"]["invented-01"]
        for item in (person["variants"]["nominal"], result["candidate"][0]):
            self.close(item["point"]["change_pmol"], 0)
            self.assertEqual(item["completed_draws"], 128)

    def test_limits(self):
        for fit in (estimator.estimate, lambda *args: regularized.estimate(*args, 10)):
            for cp in ([200] * 3, [200, 300, 220]):
                a, b = [fit([0, 60, 120], cp, v)["total_pmol"] for v in VARIANTS[:2]]
                self.close(b, 1.2 * a)
                if cp[1] == 200:
                    self.close(a, 5722.08)
            for times in ([0, 60, 119], [0, 0, 120], [1, 60, 120]):
                with self.assertRaises(ValueError):
                    fit(times, cp, VARIANTS[0])
            self.assertEqual(
                fit([0, 5, 120], [500, 100, 100], VARIANTS[0])["status"], "boundary_failed"
            )

    def test_context_and_import(self):
        clean = reference.development("id", "down-small")
        with localcontext() as ctx:
            ctx.prec = 2
            ctx.traps[Inexact] = True
            self.assertEqual(clean, reference.development("id", "down-small"))
        raw = fixtures.csv_bytes()
        for data, expected in [
            (raw, "consistent within investigated assumptions"),
            (
                raw + b"unknown,before,meal-01,0,5.5,observed,0.2,observed\n",
                "insufficiently determined",
            ),
        ]:
            result = paired.compare(fixtures.package(), data, 10)
            self.assertEqual(result["classification"], expected)
            self.assertEqual(
                result["baseline"]["people"]["invented-01"]["classification"], expected
            )
        p = fixtures.package()
        p["participants"][0]["allocation"] = "evaluation"
        with self.assertRaises(ValueError):
            paired.compare(p, raw, 10)

    def test_tuning(self):
        result = paired.tune()
        self.assertEqual(len(result["scores"]), 17)
        self.assertEqual(result["penalty"], 10)
        self.close(result["scores"][10]["mse"], 2733.0019819785102)

    def test_failures(self):
        p, r, _ = reference.development("r", "repeat", noisy=False)
        lines = r.decode().splitlines()
        for value, status, reason in [
            ("", "below_loq", "missing_or_censored_cpeptide"),
            ("", "missing", "missing_or_censored_cpeptide"),
            ("0.019", "observed", "invalid_visit"),
        ]:
            raw = lines.copy()
            raw[2] = raw[2].rsplit(",", 2)[0] + "," + value + "," + status
            item = paired.compare(p, "\n".join(raw).encode(), 10)["candidate"][0]
            self.assertEqual(item["not_attempted_draws"], 128)
            self.assertEqual(item["point"]["visits"]["before"]["reason"], reason)
        raw = r.replace(b"5.5,observed", b",missing", 1)
        point = paired.compare(p, raw, 10)["candidate"][0]["point"]
        self.assertIsNotNone(point["change_pmol"])
        self.assertEqual(point["status"], "failed")
        perturb = analysis.perturbations

        def damaged(*args):
            draws = perturb(*args)
            draws[0]["visits"]["after"][0] = 19
            return draws

        with patch.object(analysis, "perturbations", damaged):
            item = paired.compare(p, r, 10)["candidate"][0]
            self.assertEqual(item["failed_draws"], 1)
            self.assertIsNone(item["conditional_interval_pmol"])

    def test_visit_swap_and_threshold(self):
        p, raw, _ = reference.development("r", "up-large", "jitter", noisy=False)
        swapped = (
            raw.replace(b",after,", b",tmp,")
            .replace(b",before,", b",after,")
            .replace(b",tmp,", b",before,")
        )

        def points(data):
            result = paired.compare(p, data, 10)
            return [
                item["point"]["change_pmol"]
                for item in (
                    result["baseline"]["people"]["r"]["variants"]["nominal"],
                    result["candidate"][0],
                )
            ]

        for a, b in zip(points(raw), points(swapped), strict=True):
            self.assertGreater(abs(a), 1)
            self.close(a, -b)
        raw = fixtures.csv_bytes().replace(b"0.2,observed", b"0.020,observed")
        point = paired.compare(fixtures.package(), raw, 10)["candidate"][0]["point"]
        self.assertEqual(point["status"], "completed")
