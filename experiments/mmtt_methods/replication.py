"""One fixed synthetic OT-068 replication. Run as a module from the project root."""

import csv
import gzip
import hashlib
import json
import math
import platform
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from decimal import Context, Decimal, localcontext
from functools import lru_cache
from pathlib import Path

from experiments.observation_analysis import analysis, estimator, fixtures, observations

from . import timing

ROOT = Path("results/ot068-replication")
GRIDS = {
    "six": (0, 15, 30, 60, 90, 120),
    "nine": tuple(range(0, 121, 15)),
    "seventeen": tuple(i * 7.5 for i in range(17)),
}
TIMES = GRIDS["seventeen"]
# Left, apex, right, relative weight. Normalize each visit to the desired area.
CURVES = {
    "A": ((6, 21, 39, 1),),
    "B": ((31, 46, 64, 1),),
    "C": ((67, 88, 115, 1),),
    "D": ((40, 61, 88, 1),),
    "E": ((11, 23, 35, 1), (57, 75, 93, 3)),
    "F": ((24, 36, 48, 1), (70, 88, 106, 3)),
    "G": ((29, 49, 66, 1),),
    "H": ((61, 79, 118, 1),),
    "I": ((35, 62, 89, 1),),
    "J": ((18, 30, 42, 3), (90, 102, 114, 1)),
    "K": ((57, 78, 99, 1),),
    "L": ((20, 36, 52, 1), (69, 92, 115, 3)),
}
STRESSES = ("early_pulse", "late_pulse", "clearance", "assay", "baseline", "pulse_clearance")
CELLS = (
    [(key, 0, "matched") for key in ("AA", "AB", "CD", "EF", "GH", "IE", "GJ", "KL")]
    + [("GG", d, "matched") for d in (-72, 72, -360, 360)]
    + [(key, d, "matched") for key in ("AB", "CD") for d in (-360, 360)]
    + [("GG", 0, s) for s in STRESSES]
)


def center(code):
    rows = CURVES[code]
    return sum((a + b + c) * w for a, b, c, w in rows) / (3 * sum(row[3] for row in rows))


@lru_cache(maxsize=64)
def trace(code, area, stress="matched"):
    """Independent 50-digit triangular ramp solution at all clocks, in pmol/L."""
    with localcontext(Context(prec=50)):
        a, b = Decimal(".037"), Decimal(".031")
        d = Decimal(".0624") if stress in ("clearance", "pulse_clearance") else Decimal(".052")
        s = a + b + d
        gap = (s * s - 4 * b * d).sqrt()
        slow, fast = (s - gap) / 2, (s + gap) / 2
        scale = Decimal(area) / sum(row[3] for row in CURVES[code])
        pulses = [(lft, peak, end, scale * w) for lft, peak, end, w in CURVES[code]]
        if stress in ("early_pulse", "pulse_clearance"):
            pulses.append((121, 135, 149, Decimal(360)))
        if stress == "late_pulse":
            pulses.append((151, 165, 179, Decimal(360)))

        def ramp(t):
            if t <= 0:
                return Decimal(0)

            def mode(rate):
                z = rate * t
                return ((-z).exp() - 1 + z) / rate**2

            return ((b - slow) * mode(slow) + (fast - b) * mode(fast)) / gap

        def value(t):
            x = 62 / d
            for left, peak, end, amount in pulses:
                middle = ramp(t - peak)
                x += (
                    2
                    * amount
                    / (end - left)
                    * (
                        (ramp(t - left) - middle) / (peak - left)
                        - (middle - ramp(t - end)) / (end - peak)
                    )
                )
            c = x / Decimal("4.585")
            if stress == "baseline" and not t:
                c += 10
            return float(c * Decimal("1.05") if stress == "assay" else c)

        return tuple(value(Decimal(str(t))) for t in (*TIMES, timing.CHECK))


def measure(person, cell):
    pair, change, stress = CELLS[cell]
    offset = analysis.gaussian(6804, person, 0, "shared")
    outputs = []
    for i, name in enumerate(("before", "after")):
        curve = trace(pair[i], 1500 + i * change, stress if i else "matched")
        clocks = (*TIMES, float(timing.CHECK)) if i else TIMES
        outputs.append(
            [
                curve[j] + offset + 2 * analysis.gaussian(6804, person, 0, name, t)
                for j, t in enumerate(clocks)
            ]
        )
    return outputs


def vectors(person, observed):
    yield observed
    for index in range(128):
        offset = analysis.gaussian(117, person, index, "shared")
        pair = []
        for i, name in enumerate(("before", "after")):
            clocks = (*TIMES, float(timing.CHECK)) if i else TIMES
            pair.append(
                [
                    value + offset + 2 * analysis.gaussian(117, person, index, name, t)
                    for t, value in zip(clocks, observed[i], strict=True)
                ]
            )
        yield pair


def evaluate(person, observed):
    results = {}
    samples = list(vectors(person, observed))
    for schedule, times in GRIDS.items():
        indices = [TIMES.index(t) for t in times]
        rows = []
        for before, after in samples:
            a = timing.visit(times, [before[i] for i in indices])
            b = timing.visit(times, [after[i] for i in indices])
            rows.append(timing.contrast(a, b, after[-1]))
        results[schedule] = rows
    return results


def encoded(obj):
    return (json.dumps(obj, sort_keys=True, allow_nan=False, separators=(",", ":")) + "\n").encode()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def save(name, obj):
    data = encoded(obj)
    with (ROOT / name).open("xb") as stream:
        stream.write(data)
    return digest(data)


def roster():
    rows = []
    for cell, (_, _, stress) in enumerate(CELLS):
        for _ in range(256 if stress == "matched" else 128):
            rows.append((f"r{len(rows):04d}", cell))
    return rows


def batch(spec):
    i, expected = spec
    data = (ROOT / f"{i:02}.json").read_bytes()
    if digest(data) != expected:
        raise ValueError("Changed inputs")
    checksum = hashlib.sha256()
    with gzip.open(ROOT / f"{i:02}.gz", "xb", compresslevel=1) as stream:
        for pid, cell, observations in json.loads(data):
            line = encoded([pid, cell, evaluate(pid, observations)])
            stream.write(line)
            checksum.update(line)
    return checksum.hexdigest()


def _sign(x):
    return "increase" if x > 0 else "decrease" if x < 0 else "unresolved"


def summarize(cell, tag, records):
    pair, delta, stress = CELLS[cell]
    shift = center(pair[1]) - center(pair[0])
    row = dict(
        cell=cell, curve=pair, stress=stress, grid=tag, n=len(records), pmol=delta, minutes=shift
    )
    decisions = [timing.classify(rows) for rows in records]
    row["zero_count_upper95"] = 1 - 0.05 ** (1 / len(records))

    def event(key, count):
        rate = count / len(records)
        row[key] = count
        row[key + "_mcse"] = math.sqrt(rate * (1 - rate) / len(records))

    for name, i, target in (
        ("amount", 0, delta),
        ("proxy", 3, shift),
        ("corrected", 4, shift),
        ("residual", 5, None),
    ):
        signs = [d[name] for d in decisions]
        for label in ("increase", "decrease", "unresolved", "dependent", "failed"):
            event(f"{name}_{label}", signs.count(label))
        event(name + "_available", len(records) - signs.count("failed"))
        event(name + "_resolved", signs.count("increase") + signs.count("decrease"))
        values = [r[0][i] for r in records if r[0][i] is not None]
        row[f"{name}_point_n"] = len(values)
        row[f"{name}_mean"] = statistics.fmean(values) if values else None
        if target is not None:
            err = [v - target for v in values]
            row[f"{name}_bias"] = statistics.fmean(err) if err else None
            row[f"{name}_mae"] = statistics.fmean(map(abs, err)) if err else None
    for name in ("proxy", "corrected"):
        event(
            name + "_joint",
            sum(d["amount"] == _sign(delta) and d[name] == _sign(shift) for d in decisions),
        )
        event(
            name + "_joint_available",
            sum("failed" not in (d["amount"], d[name]) for d in decisions),
        )
    diff = [
        int(d["corrected"] == _sign(shift)) - int(d["proxy"] == _sign(shift)) for d in decisions
    ]
    row["timing_success_difference"] = statistics.fmean(diff)
    row["paired_mcse"] = statistics.stdev(diff) / math.sqrt(len(records))
    return row


def replay():
    """Reconstruct classifications from retained contrasts, without refitting."""
    receipt = json.loads((ROOT / "receipt.json").read_bytes())
    for name in ("plan", "inputs"):
        if digest((ROOT / (name + ".json")).read_bytes()) != receipt[name]:
            raise ValueError("Changed " + name)
    ids = roster()
    files = json.loads((ROOT / "inputs.json").read_bytes())
    hashes = receipt["batches"]
    if len(files) != len(hashes) or len(hashes) * 64 != len(ids):
        raise ValueError("Incomplete manifest")
    plan = json.loads((ROOT / "plan.json").read_bytes())
    for key, value in (("roster", ids), ("cells", CELLS), ("curves", CURVES), ("grids", GRIDS)):
        if encoded(plan[key]) != encoded(value):
            raise ValueError("Changed design")
    if plan["hashes"] != source_hashes():
        raise ValueError("Changed study sources")
    rows = []
    groups = {tag: [] for tag in GRIDS}
    offset = 0
    for i, expected in enumerate(hashes):
        if digest((ROOT / f"{i:02}.json").read_bytes()) != files[i]:
            raise ValueError("Changed measurements")
        raw = gzip.decompress((ROOT / f"{i:02}.gz").read_bytes())
        if digest(raw) != expected or raw.count(b"\n") != 64:
            raise ValueError("Changed results")
        for line in raw.splitlines():
            person, cell, results = json.loads(line)
            if (person, cell) != ids[offset] or results.keys() != GRIDS.keys():
                raise ValueError("Result roster mismatch")
            for tag in GRIDS:
                groups[tag].append(results[tag])
            offset += 1
            if offset == len(ids) or ids[offset][1] != cell:
                for tag, group in groups.items():
                    rows.append(summarize(cell, tag, group))
                    group.clear()
    if offset != len(ids):
        raise ValueError("Incomplete results")
    return rows


def source_hashes():
    return {
        str(p): digest(p.read_bytes())
        for p in (
            Path("uv.lock"),
            Path("docs/research/ot068-replication-protocol.md"),
            *(
                Path(module.__file__).resolve().relative_to(Path.cwd().resolve())
                for module in (
                    sys.modules[__name__],
                    timing,
                    analysis,
                    estimator,
                    observations,
                    fixtures,
                )
            ),
        )
    }


def main():
    ROOT.mkdir(parents=True)
    ids = roster()
    plan_hash = save(
        "plan.json",
        dict(
            roster=ids,
            cells=CELLS,
            curves=CURVES,
            grids=GRIDS,
            python=sys.version,
            platform=platform.platform(),
            hashes=source_hashes(),
        ),
    )
    files = [
        save(f"{i // 64:02}.json", [[pid, k, measure(pid, k)] for pid, k in ids[i : i + 64]])
        for i in range(0, len(ids), 64)
    ]
    inputs_hash = save("inputs.json", files)
    receipts = []
    with ProcessPoolExecutor(6) as pool:
        for h in pool.map(batch, enumerate(files)):
            receipts.append(h)
            if len(receipts) % 4 == 0:
                print(f"{len(receipts) * 64} pairs", flush=True)
    save("receipt.json", dict(plan=plan_hash, inputs=inputs_hash, batches=receipts))
    rows = replay()
    with (ROOT / "results.csv").open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
