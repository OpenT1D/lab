"""Replay the exact OT-054 point and perturbation inputs for development pairs."""

import math

from experiments.observation_analysis import analysis, fixtures

from . import reference, regularized


def _visit(ref, values, variant, penalty):
    reason = None
    fit = None
    loq = 1000 * ref["metadata"]["assay"]["cpeptide_loq_nmol_l"]
    if ref["import_errors"] or not ref["times_min"]:
        reason = "invalid_visit"
    elif any(c is None for c in ref["cpeptide_pmol_l"]):
        reason = "missing_or_censored_cpeptide"
    elif any(c is None or not math.isfinite(c) or c < loq for c in values):
        reason = "perturbed_cpeptide_below_loq_or_nonfinite"
    else:
        try:
            fit = regularized.estimate(ref["times_min"], values, variant, penalty)
        except (ValueError, ArithmeticError):
            reason = "numerical_failure"
        else:
            if fit["status"] != "completed":
                reason = "negative_inferred_secretion"
            elif None in ref["glucose_mmol_l"]:
                reason = "missing_glucose_context"
    return {"status": "failed" if reason else "completed", "reason": reason, "estimate": fit}


def _pair(refs, variant, penalty, draw=None):
    visits = {
        name: _visit(
            ref, ref["cpeptide_pmol_l"] if draw is None else draw["visits"][name], variant, penalty
        )
        for name, ref in refs.items()
    }
    a, b = (visits[v]["estimate"] for v in ("before", "after"))
    ok = all(v["status"] == "completed" for v in visits.values())
    return {
        "status": "completed" if ok else "failed",
        "visits": visits,
        "change_pmol": b["total_pmol"] - a["total_pmol"] if a and b else None,
    }


def compare(package, csv_raw, penalty):
    """One synthetic development pair. No truth, calibration or evaluation access."""
    if (
        len(package["participants"]) != 1
        or package["participants"][0]["allocation"] != "development"
    ):
        raise ValueError("Require one development pair")
    if type(penalty) not in (int, float) or penalty not in regularized.GRID:
        raise ValueError("Invalid development penalty")
    settings = fixtures.analysis_settings()
    result = analysis.evaluate(settings, package, csv_raw)
    person = next(iter(result["people"].values()))
    refs = person["references"]
    if result["work_limit_refused"] or any(len(r["times_min"]) > 6 for r in refs.values()):
        raise ValueError("Outside paired design")
    draws = person["perturbations"]
    summaries = []
    for variant in settings["variants"]:
        record = {
            "point": _pair(refs, variant, penalty),
            "draws": [{"index": d["index"], **_pair(refs, variant, penalty, d)} for d in draws],
            "not_attempted_reason": None if draws else "invalid_or_censored_observations",
        }
        summaries.append(
            {
                "id": variant["id"],
                **analysis.summarize_variant(record, settings["uncertainty"]["draws"]),
            }
        )
    return {
        "baseline": analysis.report_from_attempts({"settings": settings}, result),
        "perturbations": draws,
        "candidate": summaries,
        "classification": analysis.classify(
            summaries, context_complete=not result["import_errors"]
        ),
    }


def tune():
    """OT-068A development manifest, matched only. Return every grid score."""
    scores = {p: {"failures": [], "errors": []} for p in regularized.GRID}
    variant = fixtures.analysis_settings()["variants"][0]
    for i in range(600):
        person = f"dev-{i:03d}"
        package, raw, truth = reference.development(person, reference.FOLLOWUPS[i // 100])
        data = analysis.parse_csv(raw, package)
        refs = {v["visit_id"]: analysis.reference(v) for v in data["visits"]}
        for penalty, score in scores.items():
            pair = _pair(refs, variant, penalty)
            if pair["status"] != "completed":
                score["failures"].append((person, pair))
            else:
                expected = float(truth["after"]) - float(truth["before"])
                score["errors"].append(pair["change_pmol"] - expected)
    for score in scores.values():
        errors = score.pop("errors")
        score["mse"] = None if score["failures"] else math.fsum(e * e for e in errors) / 600
    eligible = [p for p in scores if scores[p]["mse"] is not None]
    best = min(eligible, key=lambda p: (scores[p]["mse"], -p), default=None)
    return {"penalty": best, "scores": scores}
