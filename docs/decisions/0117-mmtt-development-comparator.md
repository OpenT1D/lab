# 0117 — A development-only MMTT comparator

## Decision

Implement the [OT-068A protocol](../research/ot068a-mmtt-method-protocol.md)
from revision `87dbd60` in a separate standard-library research module.
Keep OT-054 and its versioned outputs unchanged. The new method identity
is `ot068b-anchored-first-difference/1`. Its inputs are two to six retained
readings per visit including minutes 0 and 120. The paired entry point
admits one synthetic development pair. It reuses OT-054 intake, the same
perturbation vectors and the original conditional interval and direction
rules. Returned dictionaries are for in-memory checks only.

Use the 50-digit decimal ramp solution to generate observations. Compute
truth analytically outside the fit. For the inverse, each column of
`K = H D⁻¹` represents a persistent unit step. Solve
`(K Kᵀ + λ R) α = z` by Cholesky and accumulate `Kᵀ α` to obtain the
120 increments. This limits the solve to five equations while preserving
the first jump penalty. Test it against an independently whitened,
augmented QR solve with numerical impulse responses.

## Development evidence

Use the repository's [locked environment](../development.md#set-up) and run
the following from the root.

```sh
uv run --locked python -m unittest discover -s tests -p test_mmtt_methods.py
uv run --locked python -c "from experiments.mmtt_methods.paired import tune; print(tune())"
```

The fixed development manifest uses IDs `dev-000` through `dev-599` in
consecutive groups of 100 for repeat, shift, small decrease, small increase,
large decrease and large increase. All use matched observations and seed
6801. All 17 penalties completed all 600 nominal point pairs. The minimum
mean squared error in paired change was 2,733.002 pmol² at **λ = 10**.
Carry this single value forward unchanged. This score measures tuning
performance on one invented family.

Eight targeted tests passed locally. The controls include time-step
halving for the forward reference, QR at both grid extremes and the selected
penalty, mass balance, identical samples with opposite true changes,
visit reversal, shared volume scaling, censoring, invalid input and a
failed perturbation. The tests use the protocol's numerical tolerances.
Independent scientific reproduction remains open.

## Consequences

The evaluation family is absent from the generator. Before OT-068C,
freeze its roster and the replay and storage plan, measure runtime and
storage on development examples, and preserve the development scores
with the run manifest. There is no held-out comparison, installed task
or measured-data qualification in this decision.
