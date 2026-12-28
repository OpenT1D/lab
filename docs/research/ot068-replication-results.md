# OT-068 — What nine readings recover and where timing still fails

**Internal synthetic replication, 27 December 2026.** Nine readings again
passed the original schedule test for paired mixed-meal tolerance tests
(MMTTs). They fell short when the task also required distinguishing a
timing shift from a change of shape. **Only 17 readings with the corrected
timing measure passed both tests.** One extra error in its hardest
fixed-center case would have reversed that decision.

Keep [OT-054](../observation-analysis.md) as the synthetic baseline.
Carry the 17-reading result forward only as a benchmark for independent
reproduction. Keep nine as the lower-burden comparator. A reading at
minute 150 detected a deliberately added early pulse, but often missed
other sources of error. It cannot certify the first two hours.

## What was replicated?

The [first schedule study](ot068-mmtt-timing.md) selected readings every
15 minutes from 0 to 120. The [prospective protocol](ot068-replication-protocol.md)
fixed new pairs, error streams, controls and thresholds before this run.
The two studies share kinetics and analysts. The normalized shape of
curve K and individual components of E, F and J overlap the earlier
design library. This is a repeat under new inputs within one model
family. No trial records were used.

We compared six, nine and seventeen readings on the same 4,864 pairs,
including 16 matched cases of 256 pairs and six separate stress cases of
128. Each visit had 1,500 pmol of excess secretion before any specified
change, above 62 pmol/min basal input. The first total was 8,940 pmol.
The **amount** target was the change in total secretion through minute
120, including basal. The **timing** target was the change in the center
of area of the excess input, in minutes. Unresolved intervals counted
as the desired decision only for unchanged targets. They cannot establish
equality. Disagreement across amount variants never counted as success.

### False amount directions with unchanged totals

Counts are out of 256. The last two columns give nine minus six and
the paired Monte Carlo standard error (MCSE), both in percentage points.
Letters refer to the [reference curves](ot068-replication-protocol.md#reference-cases).

| Case | Six | Nine | Seventeen | Difference | MCSE |
| --- | ---: | ---: | ---: | ---: | ---: |
| AA, repeat | 18 | 9 | 15 | −3.52 | 1.78 |
| AB, 25 min later | 60 | 20 | 15 | −15.63 | 3.22 |
| CD, 27 min earlier | 29 | 24 | 22 | −1.95 | 1.95 |
| EF, 13 min later | 13 | 11 | 13 | −0.78 | 1.35 |
| GH, 38 min later | 144 | 20 | 12 | −48.44 | 3.27 |
| IE, fixed center | 9 | 8 | 9 | −0.39 | 1.17 |
| GJ, fixed center | 253 | 24 | 11 | −89.45 | 2.08 |
| KL, fixed center | 223 | 19 | 18 | −79.69 | 2.91 |

The worst of the four timing shifts fell from 144/256 (56.25%) to
24/256 (9.38%) with nine readings and 22/256 (8.59%) with seventeen.
Including the three shape controls, six readings gave as many as
253/256 false directions. The original 10% limit permits 25. At nine,
24/256 has an MCSE of 1.82 percentage points. Neither passing result
establishes a population error rate below 10%.

Both timing measures identified the shift direction in all 256 pairs
of each of the four equal-area shifts on each grid. Every grid recovered
the amount direction in all 256 pairs of each of the six ±360 pmol cases.
Joint availability of amount and the original proxy was at least 254/256
(99.22%) in every matched case. Nine and seventeen therefore passed the
original thresholds with the stricter centroid validity check described
below. Six failed on false amount directions.

For **−72 and +72 pmol** with unchanged timing, correct amount counts
were 80 and 89 with six readings, 107 and 106 with nine, and 134 and
132 with seventeen. One +72 change was reversed with six. At nine,
17 and 11 decisions depended on assumptions and 132 and 139 were
unresolved. The extra readings still left many small changes undecided.

## Does the correction separate timing from shape?

The original proxy uses the centroid of the observed C-peptide excursion.
The [correction](ot068-replication-protocol.md#timing-and-endpoint-check)
uses mass balance and the central and peripheral amounts still present at
minute 120 to estimate the centroid of excess secretion. Both use a
measured baseline and a linear concentration interpolant. Only the
correction depends numerically on the kinetic coefficients. This
replication also requires a valid nominal fit and a centroid within
0–120 minutes for either measure. The earlier proxy checked only
that its denominator was positive. Neither uses a later measurement.

Each row holds the input center and area fixed while a single peak
becomes two. The first two counts are false timing directions. Joint
success requires both amount and timing unresolved with the correction.
Gain is the paired increase in successful **timing alone** after correction,
in percentage points with MCSE. All counts use 256 pairs.

| Grid | Case | Proxy false | Corrected false | Joint success | Gain | MCSE |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Six | IE | 17 | 97 | 155 | −31.25 | 3.01 |
| Six | GJ | 256 | 242 | 1 | +5.47 | 1.42 |
| Six | KL | 175 | 38 | 15 | +53.52 | 3.12 |
| Nine | IE | 77 | 17 | 232 | +23.44 | 3.27 |
| Nine | GJ | 256 | 42 | 190 | +83.59 | 2.32 |
| Nine | KL | 151 | 17 | 220 | +52.34 | 3.32 |
| Seventeen | IE | 87 | 23 | 224 | +25.00 | 3.27 |
| Seventeen | GJ | 256 | 25 | 221 | +90.23 | 1.86 |
| Seventeen | KL | 121 | 18 | 222 | +40.23 | 3.49 |

GJ places one quarter of the second visit's excess at a late peak near
minute 102. Both centers remain at minute 48. With nine readings, mean
timing error fell in magnitude from −6.50 to −1.11 minutes. Mean absolute
error fell from 6.50 to 1.39 minutes. Yet 42/256 (16.41%) estimates still
signaled earlier timing and joint success was 190/256 (74.22%). Both
miss the [prespecified criteria](ot068-replication-protocol.md#decisions-and-controls).
With six readings the correction even increased false flags in IE.

The original proxy failed the fixed-center test on every grid. With
seventeen readings the correction gave at most 25 false timing directions
in any fixed-center case (9.77%, MCSE 1.86 percentage points), all
changed-center signs correct and full joint availability. The lowest
joint success outside the two small changes was 221/256 (86.33%), above
the required 80%. These are descriptive screens across a finite set of
shapes. The pass is sensitive to simulation variability.

Two proxy decisions failed in CD with +360 pmol at seventeen readings.
A perturbed first-visit centroid exceeded the window in each case
(121.39 and 120.23 minutes). The signed excursion allows this when part
of the curve lies below its measured baseline. Both pairs stayed in the
denominator, leaving 254 correct proxy signs. All other proxy decisions
and every amount, corrected timing and residual decision were available.

## What can a minute-150 reading detect?

We predicted the follow-up concentration at minute 150 from the fitted
end state assuming a return to basal secretion, then subtracted that
prediction from a separate noisy reading. A residual interval excluding
zero flags a mismatch. The prediction uses no minute-150 value. The
first two hours were never refitted or rescored using the flag.

The isolated 121–149 minute pulse gave 128/128 positive flags on each
grid. The highest two-sided false alarm counts across matched cases were
51/256 with six readings, 25/256 with nine and 23/256 with seventeen.
Only the latter two passed the separate diagnostic screen. All residual
intervals were available. Zero misses in 128 trials still allows a
one-sided 95% upper bound of 2.31% on the miss rate for that pulse.

The stress cases below use nine readings and 128 pairs each. The true
0–120 change in amount and timing was zero in every case. The residual
mean is in pmol/L. The last column counts false amount directions.

| Follow-up change | Mean residual | Positive | Negative | False amount |
| --- | ---: | ---: | ---: | ---: |
| Pulse at 121–149 min | +26.87 | 128 | 0 | 6 |
| Pulse at 151–179 min | +0.18 | 8 | 9 | 5 |
| Clearance +20% | −1.32 | 1 | 12 | 128 |
| Assay +5% | +0.08 | 4 | 7 | 128 |
| Minute zero +10 pmol/L | −6.40 | 0 | 99 | 51 |
| Early extra pulse and clearance +20% | +22.88 | 128 | 0 | 128 |

The pulse starting at 151 is a negative time control. Its noiseless
observations through minute 150 equal those with no pulse. Clearance
alone produced false decreases in every pair, with only 13 residual
flags. Assay drift produced false increases throughout, with just 11
flags. A baseline error could trigger a negative flag. A positive flag
could coexist with a false amount decision in every pair. No flag
identifies the cause, and silence provides little protection against
these biases.

## Decision and limits

Close this comparison without changing the estimator, default schedule
or [OT-068C method decision](ot068c-mmtt-results.md). Preserve GJ and the
clearance and assay cases as counterexamples. A useful next test would
be independent reproduction of the corrected 17-reading result against
nine, with a new prespecified family of asymmetric and late responses
and independently constrained kinetics. Test sensitivity to baseline
error explicitly. Do not tune on these cases or add minute 150 to the
secretion target.

The [OT-067 source decision](ot067-068-mmtt-data-decision.md#reuse-and-next-step)
still requires verifiable paired clocks, specimen links, units, censoring,
assay comparability and appropriate access. The reviewed TN02 and TN05
schedules do not establish either dense grid at both visits. No imputed
draws, converter, access request, human-data analysis, sampling advice
or treatment inference follows from these experiments.

## Verification and replay

The run started on clean revision
`e9a9cbcd39b88a94ea165b0ec39cbeafe751de87` with locked CPython 3.12.13
on macOS arm64. Run from that revision in a fresh checkout. The command
creates `results/ot068-replication/` exclusively. Preserve existing
attempts. The research run is separate from the root test suite.

```sh
uv sync --locked
uv run --locked python -m unittest discover -s tests -p test_mmtt_replication.py
uv run --locked python -m experiments.mmtt_methods.replication
```

All 76 batches completed on the first attempt. Each paired result
stores a point and 128 perturbations, with three amount contrasts,
two timing contrasts and a follow-up residual. The runner's `replay()`
checks the plan, study sources, inputs, roster and uncompressed batch
digests before reconstructing the table. The plan includes platform
and Python metadata. Investigate differences across environments before
comparing hashes. Full generated inputs and draws stay outside Git.

Independent code recounted the interval signs and all 66 aggregate rows
from the saved contrasts, including failures, event counts, paired
differences, MCSEs and point errors. A separate check verified every
input against the reference generator and keyed noise, then repeated
all three fits for the first pair of each case with identical results.
Numerical tests compared the forward solution, implied input moments
and end-state prediction with fourth-order Runge–Kutta integration at
1/8 and 1/16 minute. All met the fixed relative tolerances of 10⁻⁸ for
agreement and 10⁻⁹ for refinement, with unit absolute scaling below one.
Changing only minute 150 preserved all first-window contrasts in the
isolation fixture. These are internal checks. Independent scientific
validation remains open.

| Evidence | SHA-256 |
| --- | --- |
| Plan and sources | `513b98f23b5b36cb43c8fbdde3447600ec7507b4fe487502b2eeb01d20160e1b` |
| Input manifest | `695606714c1124daccaacb2c75b45ad61196f5bea801b272ecfe1904a35a9b21` |
| Batch receipt | `81cbc9028d081f18536b534a14ff0b17de7af7a156fb937b12614a4437089ef1` |
| Aggregate CSV | `d56946f8aa22d0cd83bca971e2f411b1d62e1b059d45170d456135e8798c791e` |

The {download}`full results table <tables/ot068-replication.csv>` gives
one row per case and grid. Cells start at zero in protocol order.
Amount point errors use the nominal variant in pmol, timing errors
use minutes, and residuals use pmol/L. Bias is estimate minus truth.
Point counts include valid points even when an interval fails.
Availability requires the entire interval and point. Joint availability
also requires all amount variants. Resolved counts combine both signs.
The timing success difference is corrected minus proxy, with unresolved
as success at fixed timing. MCSEs are fractions, calculated as
`sqrt(p (1 − p) / n)` for a proportion and the sample standard deviation
of paired indicator differences divided by `sqrt(n)` for contrasts.
The zero-event upper bound is `1 − 0.05^(1/n)`, or 1.16% for 256 pairs.
Precision here concerns repeated synthetic errors for fixed curves.
