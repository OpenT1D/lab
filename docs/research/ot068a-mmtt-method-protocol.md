# OT-068A — Comparing paired MMTT secretion estimates

**Proposed protocol v1, 26 December 2026.** OpenT1D research design based on
`d20fe68819b47e1a854483d3edbc6068740b304f`. At design time, implementation,
independent reproduction and scientific review were pending. See the
[implementation follow-up](#implementation-follow-up) for subsequent results.

## Question and decision

Can smoothing the inferred input reduce error in the change in total secretion
without producing more false directions or losing more pairs? Use invented
mixed-meal tolerance test (MMTT) pairs with known inputs. Compare the existing
[OT-054 estimator](../observation-analysis.md) with one regularized estimator.
The decision is whether to investigate the latter further. Keep OT-054 as the
default throughout this study.

Follow the [paired question](ot067-068-mmtt-data-decision.md#research-question-and-estimand).
For each visit integrate whole-body secretion `q` (pmol/min) over minutes 0–120
including basal secretion. Score both amounts `S` and the signed change
`Δ = S_after − S_before` (pmol). The visits stand for baseline and month 12.
Report glucose and C-peptide traces and exposure separately. The study has
no participants, treatment effects, clinical thresholds or data-access step.

## Method and reuse decision

Reuse OT-054 intake, units, paired perturbations, failure accounting and
direction rules. Its point estimator interpolates **concentration** linearly
and adds the changes in both pools to the eliminated amount. The comparator
fits **secretion** on a fixed grid. Keep kinetics and starting state identical
between estimators so the reconstruction assumption can be examined directly.

- [Sparacino and Cobelli](https://pubmed.ncbi.nlm.nih.gov/8849464/) motivate
  regularization on a grid separate from uneven observations. We specify a
  simpler first-difference penalty here. Their stochastic input model and
  intravenous glucose application would require separate reproduction.
- The [CLAF237A23156 analysis plan, pp. 24–25](https://cdn.clinicaltrials.gov/large-docs/54/NCT01528254/SAP_000.pdf#page=24)
  describes meal-test fitting at actual sample times, penalizing slope changes
  and selecting smoothing from assay error. Its nonnegative SAS fit and
  glucose-normalized endpoint differ from this comparison. The plan does
  not establish permission to reuse the named macros.
- The [OT-053 R audit](ot053-mmtt-feasibility.md#method-and-reuse-audit) leaves
  midpoint endpoint handling, native qualification and rights open. Specify
  the new estimator independently. Defer the [glucose-dependent alternative](ot067-068-mmtt-data-decision.md#how-to-compare-secretion-methods)
  until there is a justified joint generator for glucose and secretion.

### Fit one visit

Use central and peripheral amounts `x = (X, Y)` in pmol, `e = (1, 0)ᵀ`,
`x′ = A x + e q` and `C = X/V` in pmol/L. The observed minute-zero value
`C₀` sets the initial state once per fit, including every perturbation.

```text
A = [−(k1+k3)   k2]       x(0) = V C₀ (1, f k1/k2)ᵀ
    [ k1       −k2]       qb   = k3 V C₀
```

In block `j = 1,…,120` of width `d = 1 min`, set `q_j = qb + V u_j`.
The basal reference stays fixed even for the initial inventory stress
`f ≠ 1`. For each measured `t_i > 0` define the response to a unit input
and the contribution from initialization plus basal secretion as follows.

```text
h(t) = eᵀ exp(A t) e
g_i  = eᵀ exp(A t_i) (1, f k1/k2)ᵀ + k3 ∫₀^{t_i} h(s) ds
H_ij = integral of h(t_i − s) over block j intersected with [0,t_i]
z_i  = C_i − g_i C₀
R    = σ² (I + g gᵀ) + τ² (1 − g)(1 − g)ᵀ
```

Here `1` denotes a vector of ones. The covariance accounts for independent
sample noise of SD `σ = 2 pmol/L`, including error in the shared initial
reading within a visit, and a pair-wide offset of SD `τ = 1 pmol/L`. At
equilibrium `g = 1`, so the offset cancels in the residuals. It still enters
`qb`. Fit visits separately and propagate the common offset through both.

Minimize `(Hu − z)ᵀ R⁻¹ (Hu − z) + λ ‖Du/u*‖²`, with
`u* = 1 pmol/L/min` and `Du = (u₁, u₂ − u₁, …, u₁₂₀ − u₁₁₉)`.
Penalize the first jump from basal and leave the terminal rate free.
Use exact block responses and a factored linear solve. For positive `λ` the
penalty has full rank. Report `S = 120 min × qb + V d Σu_j`, the minimum
total rate and concentration residuals. Preserve negative rates for diagnosis.

### Why a unique fit can still give the wrong direction

Six readings supply at most five post-baseline equations for 120 increments.
Include a compulsory noiseless control with basal input 54 pmol/min,
nominal equilibrium and readings at minutes 0, 15, 30, 60, 90 and 120.
Let `a` and `b` be the integrals of `h`
over minutes 1–2 and 0–1 respectively. At nominal kinetics `0 < a < b`.
In the last two blocks of the second visit alone, set the increments to
`δ` and `−δ a/b`, with `δ = +1` or `−1 pmol/L/min`. Keep all rates positive.
The last concentration changes by `a δ − b δ a/b = 0`. All previous readings
also agree, yet the true changes `V d δ (1 − a/b)` have opposite signs
(about ±0.3855 pmol, using `a ≈ 0.876514 min` and `b ≈ 0.956973 min`).
Verify agreement at the sampled times independently. The intervening traces
differ. Score one canonical constant observation file with identical IDs and
perturbations against both external truths. Require identical estimates per
method. A resolved sign cannot be correct for both.

## Independent synthetic reference

Use nominal `k1, k2, k3 = 0.037, 0.031, 0.052` per minute, `V = 4.585 L`
and `f = 1` from the OT-054 synthetic fixture. Start at equilibrium under
constant pre-meal rate `B`, with `X = B/k3` and `Y = (k1/k2) X`. Use a
single triangular response to the invented challenge at minute zero.

```text
q(t) = B + P max(0, 1 − |t − c|/w)
S    = 120 B + P w
```

| Family | B (pmol/min) | P (pmol/min) | Peak c (min) | Half-width w (min) | Before S (pmol) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Development | 70 | 56 | 30 | 20 | 9,520 |
| Evaluation | 54 | 72 | 48 | 18 | 7,776 |

Give each family six separate follow-ups. Repeat the input, move only the
peak to `120 − c`, or multiply only `P` by 0.95, 1.05, 0.5 or 1.5.
The two null cases separate repeatability from sensitivity to peak timing.
The four evaluation changes are −64.8, +64.8, −648 and +648 pmol in that
order. These are engineering contrasts with no population interpretation.

Generate concentrations independently of either inverse routine. Superpose
the exact two-pool responses to three ramps starting at `c − w, c, c + w`
with slopes `P/w, −2P/w, P/w` on the basal equilibrium. Use a high-precision
forward calculation and store the analytic amounts separately for scoring.
Never infer truth from sampled concentration, a fitted input or a reduced
schedule. Supply constant invented glucose of 5.5 mmol/L as context.
Convert C-peptide to nmol/L for import and back to pmol/L once for fitting.

### Observations and stresses

Start with measured minutes `0, 15, 30, 60, 90, 120` at both visits. Use
only retained rows, including measured endpoints. Exclude earlier and later
draws from initialization, tuning and fitting. Run one noiseless point
control per cell. For the repeated experiment add independent zero-mean
Gaussian sample errors and one common zero-mean Gaussian offset per pair
at the SDs above. Cross each follow-up with these seven conditions.

| Condition | Change from matched observations |
| --- | --- |
| Matched | Nominal generator, both full schedules and stated noise |
| Clearance | Multiply only follow-up generator k3 by 1.2 and recompute equilibrium at fixed B. Fit with unchanged kinetics. |
| Assay drift | Multiply follow-up concentrations by 1.05 before adding errors. |
| Delayed and early draws | Resample follow-up at actual minutes 0, 16, 29, 62, 88, 120. Keep those times. |
| One omitted draw | Remove minute 15 at both visits before either estimator sees the data. |
| Sparse | Retain only minutes 0, 60, 120 at both visits. |
| Excess noise | Double the independent measurement SD. Keep the assumed error model fixed. |

The six stresses run separately. Treat missing values on retained rows
separately from designs that omit a row. Use the same three OT-054 variants
for both methods at both visits in every condition. Start with nominal,
change only volume to 5.502 L, then separately change only `f` to 0.75.
Neither shared variant represents a change of clearance between visits.

## Freeze development before evaluation

1. Keep all descendants of each family in its own split. Assign one opaque
   pair ID per split, follow-up, condition and replicate. Keep the mapping
   outside the fitters. Use the OT-054 keyed Gaussian generator with seed
   6801 for development and 6802 for evaluation. For outer noise use
   `gaussian(seed, ID, 0, "shared")` and `gaussian(seed, ID, 0, visit, minute)`.
   The outer draw index stays zero because each replicate has a distinct ID.
   Freeze the ordered ID manifest before generating observations.
   Use `before` and `after` as visit IDs
   and floating-point minutes as in the OT-054 importer.
2. Tune on 100 noisy development pairs per **matched** follow-up, using
   nominal point fits only. Try `λ = 10^k` for integer `k = −8,…,8`.
   Exclude candidates with a failed development point on either visit.
   Stop if none survive. Minimize mean squared change error over the same
   600 pairs, breaking exact ties toward larger λ. Archive every score and
   failure. Freeze one λ across visits, schedules, variants and draws before
   generating any evaluation observations.
3. Use 2,500 independent outer pairs per matched evaluation follow-up and
   625 per stressed follow-up and condition. This gives 15,000 matched and
   22,500 stressed pairs. A replicate repeats measurement errors around one
   fixed pair of curves. It adds no new biological diversity.
4. Give both methods the same observed vectors. Within each outer pair,
   reuse all 128 OT-054 perturbations (seed 117, SDs 2 and 1 pmol/L) across
   both methods and all variants. Reinitialize and refit both visits on each
   draw. Never count inner draws as independent pairs. Use batches of at
   most 100 pairs, subject to all intake and storage limits. The full schedule
   costs `100 × 10 × 3 × 129 = 387,000` OT-054 interval evaluations per batch,
   below the 500,000 limit. Check runtime and storage on development first.

## Required controls before scoring

Keep controls out of the repeated-experiment denominators. Stop on unexpected
behavior and preserve the failed attempt.

| Check | Expected outcome |
| --- | --- |
| Equilibrium | For constant 200 pmol/L, nominal kinetics and equilibrium initialization, both methods recover 47.684 pmol/min and 5,722.08 pmol per visit. |
| Arithmetic | Compare forward ramps with independent numerical integration split at each corner. Compare the candidate solve with independently whitened augmented QR and check total input against pool changes plus elimination along its fitted trajectory. |
| Symmetry | Swapping visits reverses the noiseless point change. Multiplying V by 1.2 at fixed observations scales both totals and the change by 1.2. |
| Identical observations | Pass the opposite-sign control above. Changing withheld measurements cannot change a fit. |
| Incomplete input | Reject duplicate minutes, missing visits and missing endpoints, including minute 119 in place of 120. Never round, extrapolate or fill. |
| Censoring | Use fixture LOD/LOQ 0.010/0.020 nmol/L. Admit 0.020 as observed and reject observed 0.019. A blank with `below_loq` or `missing` at retained minute 15 precludes a complete pair and perturbations. |
| Context and failures | Missing glucose can leave an amount visible but prevents a complete decision. Force one failed draw and require an incomplete interval. Count unattempted draws separately. |

For arithmetic identities and independent solver checks require absolute error
at most `10⁻⁸ × max(1, |reference|)` in the stated units. This proposed
engineering check allows accumulated floating-point error while retaining
eight significant digits near unit scale. Require the independent forward
reference to stabilize ten times more tightly under step halving. Investigate
misses before proceeding. Apply OT-054's separate boundary rule to both
methods throughout. Fail a minimum total rate below −10⁻⁹ pmol/min, a
nonfinite result or a perturbed value below LOQ. Never clip or redraw.
Keep the [connected study](../decisions/0088-connected-synthetic-observation-study.md)
as a distinct regression reference. Its dense nominal tolerance and different
stimuli do not define accuracy for these sparse pairs.

## Scoring and interpretation

For each follow-up and condition, keep the full planned denominator `N`.
Report the following by method. Keep the two null cases and both signs
separate. Use paired differences only on a common denominator.

- **Primary measure.** Compare nominal change mean absolute error (MAE) on
  common completed point pairs in each matched cell. For each such pair
  compute `dᵢ = |Δ_candidate − Δ_true| − |Δ_OT054 − Δ_true|`. Report the
  six cell means of d and their equally weighted mean. Also report each
  method's completion count and errors on all its completed points.
  For both visit totals and
  the change, give signed bias, MAE and root mean squared error in pmol for
  every variant. Do not divide by a true change of zero.
- **Uncertainty.** For each variant require a completed point and all 128
  paired draws. Take linearly interpolated 2.5th and 97.5th percentiles at
  ranks `127 p` (zero-based) for each amount and the paired change.
  Record availability over N, inclusion of truth among available intervals,
  inclusions over N, mean width and misses on each side. These are conditional
  perturbation intervals. The nominal 95% label gives no coverage guarantee.
- **Direction.** Count exactly one outcome per planned pair. A required
  failure, missing context or absent attempt takes precedence. Otherwise
  classify all change intervals strictly above zero as increase and all
  strictly below as decrease. If all include zero, record unresolved. Other
  combinations are assumption-dependent. Both failure and all-unresolved
  map to OT-054's insufficiently determined category. Preserve the breakdown.
  At zero truth any consistent direction is false. At nonzero truth report
  correct/N, wrong/N and wrong among resolved decisions. Show both methods'
  joint outcome table and all failure reasons. Mark empty ratios undefined.

Following [Morris, White and Crowther, sections 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC6492164/),
report Monte Carlo standard errors from independent outer pairs. Use
`sqrt(p(1−p)/n)` for a proportion with actual denominator n, and
`sd(d)/sqrt(n)` for each primary cell on n common pairs. For contrasts in
event rates over N use the same formula on paired indicator differences
over all N pairs. Report conditional rates and RMSE separately per method.
For the primary mean sum the six squared cell standard errors, divide by
36 and take the square root. Worst-case Monte Carlo standard errors for
proportions over N are 1 percentage point matched and 2 stressed, twice
those values for paired indicator differences.
Conditional subsets can be less precise. For zero events also give the
one-sided 95% binomial upper bound `1 − 0.05^(1/n)` when n is positive.

**Decision for further study.** Require the controls, full accounting and
at least two common pairs with finite scores and a finite standard error in
each matched cell. Prioritize a second synthetic study only if the mean paired
MAE difference plus twice its Monte Carlo standard error is below zero and
the candidate meets every safeguard in every matched cell over N.

- At zero truth, no more false directions than OT-054. At nonzero truth,
  no more wrong directions and no fewer correct ones.
- No more pairs lacking a completed nominal point and no more pairs missing
  any required point. Count failed and unattempted fits alike.
- No fewer pairs with complete intervals for all three variants.

Report any stress reversals separately. This conservative
screen ranks observed engineering performance. It cannot establish equivalence,
superiority in people or a safe replacement margin. If any requirement
fails or is undefined, retain OT-054 and report which comparison blocked
progress. Any retuning requires a new protocol and fresh evaluation family.

## Reproduction and next step

OT-068B should implement the independent generator and controls first, then
the candidate in isolation. Keep existing tasks and frozen references intact.
Before OT-068C evaluation, record reviewed source and protocol revisions,
runtime and lockfile identities, exact commands, solver and precision settings,
ID and seed manifests, tuning results, observation and truth checksums and
the planned roster. Preserve first attempts, failures, per-pair results and
reconstructible summary tables outside Git. Require independent replay of
the counts and numerical checks. Version deviations with reasons and affected
cells. Label any analysis chosen after seeing results exploratory.

Workbench integration and measured-data evaluation remain separate decisions.
The [OT-067 timing investigation](ot067-068-mmtt-data-decision.md#tn02-linkage-and-timing)
can proceed independently. Synthetic recovery supplies no evidence of usable
trial records, authorized access or valid human kinetics.

## Implementation follow-up

[Decision 0117](../decisions/0117-mmtt-development-comparator.md) records
the OT-068B development implementation, selected penalty and numerical
checks. The [OT-068C results](ot068c-mmtt-results.md) report the completed evaluation and decision.
