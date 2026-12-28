# OT-068C — Paired MMTT results on 37,500 synthetic pairs

**Decision, 27 December 2026. Keep OT-054 as the synthetic baseline.**
The regularized estimator OT-068B reduced mean absolute error in paired
change by 5.29 pmol. It failed one [prespecified safeguard](ot068a-mmtt-method-protocol.md#scoring-and-interpretation).
When the true secretion curve repeated exactly, OT-068B gave 151 false
directions in 2,500 pairs, compared with 142 for OT-054. The rule allowed
no increase in any matched scenario.

The larger concern affects **both methods**. Moving the peak by 24 minutes
while keeping total secretion unchanged produced a false decline in 90.84%
of pairs with OT-054 and 83.44% with OT-068B. Agreement across the tested
assumptions offers little protection against this timing error. Keep these
results within synthetic research.

## Accuracy and the decision rule

All 37,500 planned pairs completed both methods, all three variants and
all 128 paired perturbations per variant. No points, intervals or pairs
were missing. There were no failed or unattempted draws. The 4.8 million
distinct pair-level perturbations are internal to the fits. The denominator
for the main comparison is **15,000 pairs**, with 2,500 in each row below.

The target is the change in total secretion over minutes 0–120 of a
mixed-meal tolerance test (MMTT), including basal secretion. The table
shows nominal mean absolute error (MAE) in pmol. The paired difference
is OT-068B minus OT-054. MCSE is the Monte Carlo standard error of that
difference. Each column is rounded independently.

| Follow-up | True change | OT-054 MAE | OT-068B MAE | Difference | MCSE |
| --- | ---: | ---: | ---: | ---: | ---: |
| Repeat | 0 | 41.74 | 40.18 | −1.56 | 0.30 |
| Later peak | 0 | 176.07 | 148.28 | −27.80 | 0.34 |
| Small decrease | −64.8 | 43.16 | 40.59 | −2.57 | 0.31 |
| Small increase | +64.8 | 42.85 | 40.75 | −2.10 | 0.30 |
| Large decrease | −648 | 45.52 | 46.54 | +1.01 | 0.36 |
| Large increase | +648 | 45.73 | 46.99 | +1.26 | 0.36 |
| Equal-weight mean | | 65.85 | 60.55 | −5.29 | 0.13 |

Adding twice the MCSE to the unrounded mean difference gave
**−5.023 pmol**, below the required zero. The later peak contributed
4.63 pmol of the 5.29 pmol average reduction. OT-068B had higher MAE for
both large changes.

For the repeat case, 103 false directions were common to both methods,
39 occurred only with OT-054 and 48 only with OT-068B. The rate rose from
5.68% to 6.04%, a difference of **+0.36 percentage points** with paired
MCSE **0.37 percentage points**. This small difference leaves uncertainty
about which method has the higher underlying error rate. The agreed rule
uses the observed counts. All other matched safeguards passed.

## Direction and interval performance

Each entry gives **OT-054 / OT-068B** counts out of 2,500. An interval set
that spans zero in every variant is unresolved. A mixture of resolved and
unresolved directions or opposing directions is assumption-dependent.
For either null case, every resolved direction is false.

| Follow-up | Correct | False or wrong | Unresolved | Assumption-dependent |
| --- | ---: | ---: | ---: | ---: |
| Repeat | — | 142 / 151 | 2,330 / 2,336 | 28 / 13 |
| Later peak | — | 2,271 / 2,086 | 194 / 380 | 35 / 34 |
| Small decrease | 619 / 675 | 4 / 1 | 1,813 / 1,784 | 64 / 40 |
| Small increase | 664 / 724 | 5 / 4 | 1,774 / 1,728 | 57 / 44 |
| Large decrease | 2,500 / 2,500 | 0 / 0 | 0 / 0 | 0 / 0 |
| Large increase | 2,500 / 2,500 | 0 / 0 | 0 / 0 | 0 / 0 |

For a small increase, correct decisions rose from 26.56% to 28.96% of
all pairs. Among resolved pairs, wrong decisions fell from 5/669 to 4/728.
For a small decrease, the corresponding errors were 4/623 and 1/676.
For each large-change direction, zero observed errors in 2,500 pairs
gives a one-sided 95% binomial upper bound of 0.120% per method.

### How timing creates a false decline

![Equal secretion amounts with peaks at minutes 48 and 72 and the corresponding six sampled C-peptide values](figures/ot068c-peak-shift.svg)

In this noiseless control each visit produced exactly 7,776 pmol. The
right-hand lines connect sampled concentrations. The first three readings
coincide. At minute 60 the concentration fell from 337.4 to 239.8 pmol/L
between visits. At minute 90 it rose from 256.4 to 311.5 pmol/L. The
inferred change was −175.67 pmol with OT-054 and −147.49 pmol with OT-068B
even before adding noise.

In the noisy later-peak case the nominal change intervals contained zero
in only 229/2,500 and 407/2,500 pairs, respectively. Their mean widths were
203.76 and 193.98 pmol. For a repeated curve the same intervals contained
zero in 2,348 and 2,342 pairs. The nominal 95% perturbation intervals
describe sensitivity to the specified error model. They do not capture all
reconstruction errors.

Errors can also cancel between visits. In the matched repeat case the
nominal before-visit bias was +37.93 pmol for OT-054 and +57.81 pmol for
OT-068B. The change biases were only +0.92 and +0.84 pmol. Evaluating the
change alone would hide errors in both amounts.

## Separate stresses

Each entry is the number of false or wrong directions for **OT-054 /
OT-068B** out of 625. Each stress changes one feature. Counts of zero can
include unresolved pairs. The [tables](#aggregate-tables) distinguish them.

| Stress | Repeat | Later peak | −64.8 | +64.8 | −648 | +648 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Follow-up clearance +20% | 625 / 625 | 625 / 625 | 0 / 0 | 625 / 625 | 0 / 0 | 625 / 625 |
| Follow-up assay +5% | 625 / 625 | 610 / 624 | 625 / 625 | 0 / 0 | 0 / 0 | 0 / 0 |
| Shifted draw times | 138 / 185 | 60 / 34 | 0 / 0 | 28 / 29 | 0 / 0 | 0 / 0 |
| Omit minute 15 | 41 / 44 | 575 / 541 | 2 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Only 0, 60 and 120 | 42 / 45 | 625 / 625 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Double independent noise | 204 / 203 | 476 / 439 | 44 / 44 | 28 / 26 | 0 / 0 | 0 / 0 |

- Raising only the follow-up generator's elimination rate while fitting
  unchanged kinetics reversed even the +648 pmol increase in every pair.
  Positive assay drift reversed every small decrease. Both methods share
  these vulnerabilities.
- Actual follow-up draws at minutes 0, 16, 29, 62, 88 and 120 were used
  as measured. With a repeated curve OT-068B's MAE exceeded OT-054's by
  7.14 pmol. With the later peak it was 9.12 pmol lower. The benefit varies
  with how sampling aligns with the input.
- With only three draws, later-peak MAE reached 1,470.22 and 1,564.09 pmol.
  This reverses OT-068B's advantage for the same peak shift on the full
  schedule. Both methods reported a false decline in all 625 later-peak pairs.

## Recommendation

Do not advance this candidate to a second comparative study or make it
the workbench default under the current rule. Keep OT-054 for synthetic
rehearsal and use the shifted-peak case as a required counterexample.
Before interpreting a paired direction, determine whether the available
draws can distinguish a change of timing from a change of amount.

The next research question is which additional observations or independent
kinetic information would resolve that ambiguity. Specify a new sampling
protocol with displaced and differently shaped equal-area peaks, explicit
visit-specific clearance and assay checks, and a rule for withholding a
direction when plausible inputs disagree. Preserve the current result and
reserve a fresh evaluation family for any new design. Continue the
[OT-067 draw-time investigation](ot067-068-mmtt-data-decision.md#tn02-linkage-and-timing)
separately. This synthetic study cannot qualify a trial dataset or support
individual clinical interpretation.

The [subsequent sampling study](ot068-mmtt-timing.md) selected additional
minutes 45, 75 and 105 for synthetic replication. It also exposed a timing
error when one peak becomes two at unchanged total and center of area.

## What was compared

The [prospective protocol](ot068a-mmtt-method-protocol.md) specifies six
changes and seven observation conditions. For each change, the main
comparison used 2,500 pairs at minutes 0, 15, 30, 60, 90 and 120. Each of six
separate stresses used 625 new pairs per change. In total, 15,000 matched
pairs and 22,500 stressed pairs share one invented evaluation family.
Replication varies assay noise around fixed curves. It supplies Monte Carlo
precision conditional on those curves.

The target is the whole-body amount secreted over both hours including
basal secretion, in pmol. Subtract the before amount from the after amount.
The before visit has a basal rate of 54 pmol/min and a triangular increment
72 pmol/min high with half-width 18 minutes. Its total is 7,776 pmol.
The two null cases either repeat the input or shift its peak. The four
nonzero cases change peak height by ±5% or ±50%.

[OT-054](../observation-analysis.md) interpolates concentration linearly.
[OT-068B](../decisions/0117-mmtt-development-comparator.md) fits 120
one-minute secretion rates with a first-difference penalty. The development
choice of λ = 10 stayed fixed in all fits. Both estimators received the
same retained rows and the same 128 inner perturbations per pair. The three
required variants were nominal, 20% higher volume and 75% of the nominal
initial peripheral inventory. Both visits were reinitialized on every draw.

A direction requires all three paired change intervals to lie strictly on
the same side of zero. Disagreement with at least one resolved variant is
assumption-dependent. If all three contain zero, the pair is unresolved.
A missing required fit takes precedence. For a null input any consistent
direction is false. For nonzero inputs, a wrong direction has the opposite
sign. Accuracy, availability and direction are separate outcomes.

## Evidence and replay

The run started on a clean tree at
`9639d1b1f168f703533f5b433c84d0d6cb9223a4` using CPython 3.12.13 on
macOS arm64 with the locked root environment. The study used one-off
local scripts and the unchanged estimators. The development entry point
retains its allocation check. The evaluation runner used OT-054
`analysis.evaluate` with synthetic evaluation packages, then passed its visit
references and perturbations to OT-068B `paired._pair` and the shared
`summarize_variant`. No new installed task was added.

To reconstruct the assignment, enumerate follow-ups in the order repeat,
shift, small decrease, small increase, large decrease, large increase.
Within each, enumerate matched, clearance, drift, jitter, omitted draw,
sparse and excess noise, then zero-based replicates. Assign consecutive
IDs `e00000` through `e37499`. Use the protocol's 50-digit decimal ramp
response, convert to binary64 pmol/L before drift and outer noise, and
divide by 1,000 for CSV. Use seed 6802 with index zero, visit IDs
`before` and `after` and floating-point minutes. Inner draws use seed 117.
The 42 noiseless controls are separate from all scored pairs.

The Git-ignored archive `results/ot068c/` holds the run scripts, frozen
plan, 17 development scores, input files, separate truth, controls,
first-attempt results in 375 batches of 100, checksums and scoring tables.
For each fit the archive preserves point details, draw totals and minimum
rates for both visits, plus any failed draw records. It omits full successful
inner rate trajectories. The study uses no participant records.

The eight OT-068B tests passed before generation. All 42 noiseless controls
passed the independent forward integration, augmented QR and volume checks.
Rechecking all 420,000 input rows confirmed the intended times and noise.
A second calculation from the stored visit totals reproduced all interval
bounds and directions. A separate reader recounted joint decisions, errors
and safeguards across all pairs. Direct refitting of the first pair in
each cell reproduced 65,016 individual visit fits, comparing point records
and draw totals and minima. These are internal checks. Independent scientific
reproduction remains open.

| Archived identity | SHA-256 |
| --- | --- |
| Root lock | `6681248ff966ad33f728b3d6f1bb109b17415e600c55e445e5f451d503032598` |
| Local runner | `1dba30c4e0b987614928cd5f489b14de3a130eae91199cf0188ca4057b6b6b34` |
| Plan and ordered IDs | `bed947043c20d1ba7a128e963082672bee761f2554fdedc2e01f4670e80ac28a` |
| Input manifest including truth | `44bb72eb45a94d99626cd75a7f311e7bf5123792b4c6e064c41d9d2ef36f582c` |
| Receipt listing uncompressed batch digests | `725e93f2d1559485a5ff13c86c422565cec90122c9771b4b0d75526f8e723eef` |

## Aggregate tables

These CSV files give cell-level results. Rates are fractions. Empty fields
denote inapplicable or undefined quantities. A zero-event upper bound
appears only for zero events with a positive denominator.

- {download}`Paired MAE contrasts <tables/ot068c-comparison.csv>` lists
  common counts, MCSE and missed safeguards. Only matched rows decide
  progression.
- {download}`Amounts and intervals <tables/ot068c-accuracy.csv>` gives
  signed bias, MAE, root mean squared error, mean interval width, inclusion,
  misses on either side and failure counts for each visit and the change
  in each variant. Errors and widths are in pmol. Failure counts describe
  the paired variant and repeat across its three outcomes.
- {download}`Direction counts <tables/ot068c-directions.csv>` includes
  conditional errors among resolved decisions.
- {download}`Joint outcomes <tables/ot068c-joint.csv>` uses OT-054 first and
  OT-068B second in each double-underscore column.
- {download}`Paired event rates <tables/ot068c-events.csv>` includes
  discordant counts, differences and MCSE. Incorrect means false at zero
  and wrong at nonzero truth.
- {download}`Mean sampled traces and exposure <tables/ot068c-exposure.csv>`
  gives the visit's trapezoidal area and time average at the minute-zero
  row. Invented glucose was constant at 5.5 mmol/L throughout. C-peptide
  concentration and exposure are separate from secretion amounts.
