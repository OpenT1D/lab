"""Independent numerical and evidence checks for OT-068's fixed synthetic series."""

import json
import tempfile
import unittest
from itertools import pairwise
from pathlib import Path
from unittest.mock import patch

from experiments.mmtt_methods import replication as rep
from experiments.mmtt_methods import timing


def integrate(rhs, state, start, stop, steps_per_minute):
    """Fixed-step RK4. Steps end at every corner and observation time."""
    h = 1 / steps_per_minute
    for i in range(round((stop - start) * steps_per_minute)):
        t = start + i * h

        def advance(slope, width):
            return [x + width * dx for x, dx in zip(state, slope, strict=True)]

        k = rhs(t, state)
        m = rhs(t + h / 2, advance(k, h / 2))
        n = rhs(t + h / 2, advance(m, h / 2))
        p = rhs(t + h, advance(n, h))
        rate = [(a + 2 * b + 2 * c + d) / 6 for a, b, c, d in zip(k, m, n, p, strict=True)]
        state = advance(rate, h)
    return state


def forward(code, amount, stress, resolution):
    pulses = rep.CURVES[code]
    weights = sum(p[3] for p in pulses)
    terms = [(a, b, c, w * amount / weights) for a, b, c, w in pulses]
    if stress in ("early_pulse", "pulse_clearance"):
        terms.append((121, 135, 149, 360))
    if stress == "late_pulse":
        terms.append((151, 165, 179, 360))
    clearance = 0.052 * (1.2 if stress in ("clearance", "pulse_clearance") else 1)

    def rhs(t, state):
        x, y = state
        q = 62
        for a, b, c, area in terms:
            if a <= t <= c:
                q += 2 * area / (c - a) * min((t - a) / (b - a), (c - t) / (c - b))
        dy = 0.037 * x - 0.031 * y
        return q - clearance * x - dy, dy

    x = 62 / clearance
    state = (x, x * 0.037 / 0.031)
    values = []
    left = 0
    for right in (*rep.TIMES, 150):
        state = integrate(rhs, state, left, right, resolution)
        c = state[0] / 4.585
        values.append(c * 1.05 if stress == "assay" else c)
        left = right
    if stress == "baseline":
        values[0] += 10
    return values


def inverse(times, values, steps):
    """Integrate the implied input itself instead of using moment identities."""
    state = (0, 0, 0, 0, 0)
    for (a, b), (u, v) in zip(pairwise(times), pairwise(values), strict=True):
        slope = (v - u) * 4.585 / (b - a)

        def rhs(t, s, a=a, u=u, slope=slope):
            x = 4.585 * (u - values[0]) + slope * (t - a)
            dy = 0.037 * x - 0.031 * s[0]
            extra = slope + dy + 0.052 * x
            return dy, extra, t * extra, x, t * x

        state = integrate(rhs, state, a, b, steps)
    y, mass, moment, area, first = state

    def decay(t, s):
        dy = 0.037 * s[0] - 0.031 * s[1]
        return -0.052 * s[0] - dy, dy

    x = 4.585 * (values[-1] - values[0])
    x150 = integrate(decay, (x, y), 120, 150, steps)[0]
    return (
        mass + 120 * 0.052 * 4.585 * values[0],
        first / area,
        moment / mass,
        values[0] + x150 / 4.585,
    )


class ReplicationTests(unittest.TestCase):
    def compare(self, actual, coarse, fine):
        for v, c, f in zip(actual, coarse, fine, strict=True):
            self.assertAlmostEqual(c, f, delta=1e-9 * max(1, abs(f)))
            self.assertAlmostEqual(v, f, delta=1e-8 * max(1, abs(f)))

    def test_reference(self):
        expected = [22, 47, 90, 63, 62, 75, 48, 86, 62, 48, 78, 78]
        self.assertEqual([rep.center(k) for k in "ABCDEFGHIJKL"], expected)
        cases = {(p[0], 1500, "matched") for p, _, _ in rep.CELLS}
        cases.update((p[1], 1500 + d, s) for p, d, s in rep.CELLS)
        for args in sorted(cases):
            with self.subTest(case=args):
                self.compare(rep.trace(*args), forward(*args, 8), forward(*args, 16))
        quiet = rep.trace("G", 1500)
        self.assertEqual(quiet, rep.trace("G", 1500, "late_pulse"))
        pulse = rep.trace("G", 1500, "early_pulse")
        self.assertEqual(quiet[:-1], pulse[:-1])
        self.assertGreater(pulse[-1], quiet[-1])

    def test_moments_and_endpoint_prediction(self):
        for times in rep.GRIDS.values():
            values = [rep.trace("L", 1500)[rep.TIMES.index(t)] for t in times]
            nominal, _, _, *moments = timing.visit(times, values)
            self.compare([nominal, *moments], inverse(times, values, 8), inverse(times, values, 16))
        constant = timing.visit([0, 120], [260, 260])
        self.assertEqual(constant[3:], [None, None, 260])
        self.assertEqual(timing.visit([0, 120], [19, 260]), [None] * 6)
        self.assertIsNone(timing._center(-1, 200))
        self.assertIsNone(timing._center(121, 1))

    def test_masks_and_late_isolation(self):
        pid = "control"
        first, second = rep.measure(pid, 0)
        full = rep.evaluate(pid, [first, second])
        changed = rep.evaluate(pid, [first, second[:-1] + [second[-1] + 30]])
        for name, times in rep.GRIDS.items():
            self.assertEqual(len(full[name]), 129)
            for x, y in zip(full[name], changed[name], strict=True):
                self.assertEqual(x[:5], y[:5])
                self.assertAlmostEqual(y[5] - x[5], 30)
            self.assertEqual([t for t in rep.TIMES if t in times], list(times))
        second[rep.TIMES.index(45)] += 8
        shifted = rep.evaluate(pid, [first, second])
        self.assertEqual(full["six"], shifted["six"])
        self.assertNotEqual(full["nine"], shifted["nine"])

    def test_sign_failure_and_joint_accounting(self):
        records = [[1, 1, 1, -3, 5, 0] for _ in range(129)]
        self.assertEqual(
            timing.classify(records),
            dict(amount="increase", proxy="decrease", corrected="increase", residual="unresolved"),
        )
        for row in records:
            row[2] *= -1
        self.assertEqual(timing.classify(records)["amount"], "dependent")
        records[-1][0] = None
        records[0][3] = None
        self.assertEqual(timing.classify(records)["amount"], "failed")
        row = rep.summarize(0, "six", [records, [[0] * 6 for _ in range(129)]])
        self.assertEqual(
            (row["corrected_joint"], row["corrected_joint_available"], row["corrected_available"]),
            (1, 1, 2),
        )
        with self.assertRaises(ValueError):
            timing.classify(records[1:])

    def test_integrity_on_small_fixture(self):
        ids = [(f"fixture{i}", 0) for i in range(64)]
        empty = {k: [[0] * 6] * 129 for k in rep.GRIDS}
        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(rep, "ROOT", Path(tmp) / "results" / "new"),
            patch.object(rep, "roster", return_value=ids),
            patch.object(rep, "evaluate", return_value=empty),
            patch.object(rep, "ProcessPoolExecutor") as pool,
        ):
            pool.return_value.__enter__.return_value.map = map
            rep.main()
            self.assertEqual([row["n"] for row in rep.replay()], [64] * 3)
            with self.assertRaises(FileExistsError):
                rep.main()
            with patch.object(rep, "source_hashes", return_value={}):
                with self.assertRaisesRegex(ValueError, "sources"):
                    rep.replay()
            plan = json.loads((rep.ROOT / "plan.json").read_bytes())
            self.assertEqual(plan["roster"][0], ["fixture0", 0])
            for name in ("plan.json", "inputs.json", "00.json"):
                path = rep.ROOT / name
                original = path.read_bytes()
                path.write_bytes(original + b" ")
                with self.assertRaisesRegex(ValueError, "Changed"):
                    rep.replay()
                path.write_bytes(original)
