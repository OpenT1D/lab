# OT-068 — Extra MMTT draws to separate timing from total secretion

**Synthetic study, 27 December 2026.** Carry forward **45, 75 and 105 minutes
together** for independent synthetic replication. Added at both visits, they
give nine readings every 15 minutes from 0 to 120. This was the shortest
of eleven evaluated schedules to meet the preselected criteria in
3,584 matched synthetic pairs. Another 1,536 pairs served as separate
stress tests, for 5,120 pairs in total. The nine-reading schedule adds
six draws across the pair. The 17-reading reference also passed.

The largest fraction of false amount directions across four equal-area
shifts fell from **74.2% with six readings to 9.0% with nine**. The worst
case changed between schedules. More frequent measurements did not fix
a separate problem. A change in the *shape* of the response could still
look like a change in timing. This is a research candidate for synthetic
mixed-meal tolerance tests (MMTTs), with no recommendation for sampling
people.

## Which additional minutes helped?

![False amount directions across eleven schedules. Only the two uniformly spaced schedules stay under 10% in all four cases.](figures/ot068-timing.svg)

The six original times were 0, 15, 30, 60, 90 and 120 minutes. Each added
quarter-hour reading splits one of the three remaining 30-minute gaps.
Adding only 45 and 75 minutes worked relatively well for the double peak,
yet produced 236 false directions in 256 pairs for the later, wider peak.
Adding only minute 75 produced a false direction in all 256 pairs in
three cases and in 205/256 for the earlier single peak. A single extra
point can change how interpolation weights the peak at one visit more
than at the other.

The separate noiseless design search also tested off-center additions.
The best single addition (110 minutes) and best pair (80 and 100 minutes)
still left worst-case apparent changes of 862 and 735 pmol in the design
library. With all three quarter-hour additions this fell to 67 pmol.
Only the selected schedules and prespecified comparators went through
the noisy evaluation.

The [previous noiseless 48-to-72-minute peak shift](ot068c-mmtt-results.md#how-timing-creates-a-false-decline)
illustrates this imbalance. True change remained zero. The six-reading
estimate was −175.67 pmol. Adding only minute 75 reversed the estimated
sign to +158.20 pmol. Filling all three gaps reduced the error to +16.24 pmol.
This historical case was separate from the new comparison.

### Paired results on fresh inputs

Each entry counts false increases or decreases in total secretion among
256 pairs with unchanged totals. Each schedule sees the same measurements
at shared times. Differences and paired Monte Carlo standard errors (MCSE)
are in percentage points, nine readings minus six.

| Change in the input | Six | Nine | Seventeen | Difference | MCSE |
| --- | ---: | ---: | ---: | ---: | ---: |
| Repeat, unchanged | 18 | 10 | 15 | −3.13 | 1.45 |
| Single peak 24 min later | 190 | 17 | 16 | −67.58 | 3.41 |
| Single peak 32 min earlier | 17 | 23 | 11 | +2.34 | 1.99 |
| Double peak 14 min later | 139 | 15 | 21 | −48.44 | 3.59 |
| Later, wider peak | 88 | 11 | 12 | −30.08 | 3.03 |
| One peak becomes two, same center | 150 | 12 | 12 | −53.91 | 3.49 |

The earlier peak is the exception. Nine readings gave six more false
directions than six readings. The observed 23/256 rate of 8.98% had an
MCSE of 1.79 percentage points. The 10% screen is close enough that a
new run could cross it. With 17 readings the worst rate was 21/256
(8.20%), on the double peak. Both schedules had the same lowest joint
separation count of 233/256 across the four shifts. The choice of nine
follows the draw-count rule and does not establish a global optimum.

### Timing, amount and their combination

The timing proxy detected the correct direction in all 256 pairs of
each of the four equal-area shifts on every schedule. The gain from nine
readings came from avoiding spurious **amount** decisions. For the single
peak 24 minutes later, correct timing with unresolved amount rose from
62 to 236 pairs. At nine readings, 17 pairs had a false amount direction
and three were assumption-dependent.

For changes of ±360 pmol, nine readings recovered the amount direction
in all 256 pairs of each of six cases, including all four with a simultaneous
timing shift. Both directions were correct in every combined case.
For amount alone, timing remained unresolved in 241/256 decreases and
243/256 increases.

Small changes were harder. The table gives correct amount decisions out
of 256 when timing was fixed. No opposite amount signs occurred at nine
or seventeen readings in these cells.

| True change | Six | Nine | Seventeen |
| --- | ---: | ---: | ---: |
| −72 pmol | 48 | 89 | 122 |
| +72 pmol | 74 | 111 | 130 |

### Why the timing proxy still needs work

Replacing one peak with two preserved both total secretion and its
center of area at minute 47. The nine-reading proxy falsely indicated
a timing shift in **214/256** pairs. Both outcomes remained unresolved
in only 40 pairs. With 17 readings the proxy still gave 230 false timing
directions. This shape-only timing error was outside the selection criteria.

An exploratory check after scoring helps explain the effect. Numerical
integration of the noiseless C-peptide excursion gave centers of 66.28 and
64.32 minutes through minute 120. Extending only this diagnostic integral
to minute 1,200 brought both to 89.18 minutes under fixed kinetics,
known basal input and no further excess secretion after minute 120.
This calculation supplies no evidence that one late sample would recover
the missing tail. The finite window captures
different fractions of the two curves' tails. The fitted data and the
secretion target ended at minute 120 throughout. A C-peptide timing flag
alone cannot identify a change in the underlying secretion timing.

## When to withhold a direction

The prespecified sensitivity check widened the nominal decision boundary
by the largest spurious change in the noiseless equal-area design library.
A consistent amount interval had to lie entirely beyond this margin as
well. For nine readings the margin was 66.96 pmol. It removed all false
directions in the six matched null cells and retained every ±360 pmol
direction. It also reduced correct decisions for −72 and +72 pmol to
10 and 19 out of 256. A margin learned from a finite shape library is
a sensitivity check, with no guaranteed protection on new shapes.

Each stress used 128 new pairs per case. Results below use nine readings.

- With follow-up clearance raised by 20% and fitted kinetics unchanged,
  every +360 pmol increase was reported as a decrease. All 128 wrong signs
  survived the timing margin.
- A 5% upward assay shift produced false increases in all 128 repeats.
  All survived the timing margin. A true −360 pmol decrease was reversed
  in 34 pairs before the margin and three after it.
- With shifted collection times, the follow-up grid was 0, 13, 28, 43,
  58, 73, 92, 103 and 120 minutes. The repeat and later single peak
  produced 8 and 10 false amount directions. The timing margin expanded
  to 208.92 pmol on these unequal grids, retaining 119/128 true increases
  and 114/128 true decreases of 360 pmol. Compute the minimum and maximum
  library error on each grid separately. Use the larger of the follow-up
  maximum minus the first minimum and the first maximum minus the
  follow-up minimum.

Keep the stress results visible as failure diagnostics. Withhold an
interpreted amount direction when assay comparability or stability of
clearance cannot be supported. More samples alone do not resolve either
source of bias.

## Next research decision

The [replication protocol](ot068-replication-protocol.md) and
[results](ot068-replication-results.md) address the following proposal.

Replicate the nine-reading schedule against six and seventeen on new
profiles, with particular attention to early peaks, late tails, unequal
peak weights and small changes. Preserve the observed failure cases as
controls. Before evaluating a new timing rule, require an explicit limit
on false timing flags under shape changes with a fixed center. Test whether
an independent clearance constraint or a later observation used only to
characterize the tail reduces those errors. Keep the 0–120 minute secretion
target fixed and justify any extra observation window separately.

Keep the existing software defaults. The reviewed
[TN02](ot067-068-mmtt-data-decision.md#tn02-linkage-and-timing)
and [TN05](ot067-068-mmtt-data-decision.md#source-and-minimum-crosswalk)
schedules list the original six times within 0–120 minutes. Neither
establishes paired readings at 45, 75 and 105 minutes.
Do not impute missing draws or infer trial availability from this simulation.

## Design and interpretation

The [earlier paired study](ot068c-mmtt-results.md) found false declines
when a secretion peak moved later without changing its area. This follow-up
keeps [OT-054](../observation-analysis.md) fixed. The [OT-068B development
comparator](../decisions/0117-mmtt-development-comparator.md) accepts at
most six readings and missed a progression criterion. Only the observation
schedule changes between comparisons here.

Two studies motivate distinct parts of the question. [Besser et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3554273/)
reported differences in C-peptide peak timing in pediatric MMTTs and
evaluated a single 90-minute concentration against peak and area measures.
[Hovorka et al.](https://pubmed.ncbi.nlm.nih.gov/9628272/) investigated
sampling for recovery of a known C-peptide infusion over 240 minutes.
Neither study establishes a schedule for our paired 120-minute secretion
target. All schedules and thresholds here are synthetic engineering choices.

### Two distinct outcomes

- **Amount.** Whole-body secretion over minutes 0–120, including basal
  secretion. Subtract the first visit total from the second in pmol.
  Reuse the [OT-068A direction rule](ot068a-mmtt-method-protocol.md#scoring-and-interpretation).
  A resolved direction requires agreement of all three variant intervals
  strictly above or below zero. Each requires a valid point and all 128
  draws. Keep assumption dependence, all-unresolved and failure distinct.
- **Timing.** The reference is the center of area of the input above basal.
  For a triangle this is the mean of its three time coordinates. For the
  observed proxy, subtract that visit's minute-zero C-peptide, interpolate
  linearly and divide the integral of time times concentration excursion
  by the integral of the excursion. Keep negative deviations. Nonpositive
  denominator invalidates the proxy. Use the same draws and central 95%
  perturbation interval for its paired change. A positive interval signals
  later timing and a negative one earlier timing. This measures a shift in
  the observed response. Clearance and the 120-minute cutoff can distort it.
- **Joint separation.** For a timing-only change, require correct timing and
  all amount intervals containing zero. For an amount-only change, require
  the correct amount direction and an unresolved timing interval. For both
  changing, require both signs correct. For neither changing, require both
  unresolved. An unresolved interval cannot demonstrate equality.

The primary measure is the highest false amount fraction across four
equal-area timing changes. For further synthetic testing, require at most
10% false amount directions in **each** of six matched null cells, at least
90% correct timing in each of the four timing changes, at least 90% correct
amount directions in every matched ±360 pmol cell and at least 99% joint
availability in each matched cell. Use unrounded counts over all planned pairs.
Choose fewest draws among passing schedules, then lowest primary fraction,
then chronological order. The 10% screen allows about twice the nominal 5%
tails for simulation variability and reconstruction error. These are
descriptive criteria without a clinical interpretation or multiplicity
adjustment. The small-change cells test limitations separately.

### Separate design and evaluation families

Keep minutes 0, 15, 30, 60, 90 and 120. Search one to three additions
from 40, 45, 50, 70, 75, 80, 100, 105 and 110 minutes with at least
ten minutes between draws. For each of 84 schedules, generate 81
noiseless symmetric triangular increments with half-width 12, 18 or
21 minutes and peaks every three minutes from 21 to 99. All have area
1,440 pmol above a basal rate of 60 pmol/min. Minimize the range of nominal total errors across curves at
each draw count. This is the largest spurious paired change possible
within that finite library. Keep the three winners, all subsets of the
three missing quarter-hour readings, and a dense reference every 7.5 minutes.
Removing duplicates gives eleven schedules. The previous OT-068C case
is a historical check only.

The new family starts in equilibrium at 60 pmol/min. Each first visit
has 7,200 pmol basal and 1,440 pmol additional secretion. Letters denote
triangles by onset, apex and end in minutes. Double peaks divide the
incremental area equally. These are invented inputs.

| Label | Coordinates | Center of area (min) |
| --- | --- | ---: |
| A | 22, 37, 61 | 40 |
| B | 46, 61, 85 | 64 |
| C | 58, 79, 100 | 79 |
| D | 26, 47, 68 | 47 |
| E | 27, 47, 67 | 47 |
| F | 9, 23, 37 and 57, 71, 85 | 47 |
| G | 23, 37, 51 and 71, 85, 99 | 61 |
| H | 69, 86, 111 | 88.67 |

The 14 matched cells each use 256 independent error realizations.
In order, use AA, AB, CD, FG, BH and EF at equal area, AA with −72,
+72, −360 and +360 pmol, then AB and CD each with −360 and +360 pmol.
Only follow-up incremental area changes. The first letter is the before
visit. AB, CD and FG are pure translations. BH shifts and changes shape.
EF changes shape with fixed centroid.

Each stress uses four new cells of 128 pairs in order AA and AB at equal
area, then AA with +360 and −360 pmol. Apply one follow-up change at a
time. Raise generator k3 by 20% and re-equilibrate at the same basal
rate, or raise assay concentrations by 5% before adding errors, or shift
interior times alternately +2 and −2 minutes on the ordered union of
scheduled times. Retain the actual times in each fit. The alternating
pattern belongs to the union and can differ on a subset.

## Verification and replay

The run started on a clean tree at
`ca7da742eb0d75d514ba27b62c765363a0feff35` with CPython 3.12.13 on
macOS arm64 and the locked root environment. The Git-ignored local
archive `results/ot068-timing/` contains the design, run scripts, ordered
IDs, observations, analytic controls, first attempts, scores and batch
checksums. No application, estimator or frozen reference changed.

Assign IDs `p0000` through `p5119` in the order above. Use the
[OT-068A noise and kinetic conventions](ot068a-mmtt-method-protocol.md)
with outer seed 6803, index zero, actual floating-point minutes and
inner seed 117. Draw a shared pair offset of SD 1 pmol/L and independent
sample errors of SD 2 pmol/L. The same retained sample has the same
measurement and perturbation in every schedule. Mask before estimating.
Keep glucose at 5.5 mmol/L as context. Each pair supplies eleven dependent
schedule results. Treat the pair as the independent unit. The number of
replicates measures precision over synthetic noise for a fixed pair of
curves. It does not measure between-person variation.

For each event the paired contrast is the schedule indicator minus
the original six-reading indicator. Compute the Monte Carlo standard
error as the sample standard deviation of that difference divided by
the square root of the cell size. A single event proportion has worst-case
standard error 3.13 percentage points for 256 pairs and 4.42 for 128.
The one-sided 95% binomial upper bounds after zero events are 1.16% and
2.31%, respectively. These are per-cell summaries.

The 50-digit decimal ramp calculation was checked against independent
fourth-order Runge–Kutta integration at every retained time, including
half minutes. Halving the time step from 1/8 to 1/16 minute met the
relative stability requirement of 10⁻⁹. Maximum absolute concentration
discrepancy was below 8 × 10⁻¹⁰ pmol/L. All 204,800 generated measurement
rows were checked for time, identity, units and keyed noise.

All 5,120 pairs completed all eleven schedules, giving 56,320 paired
decisions. There were no failed fits or missing centroid estimates.
An independent calculation on the saved totals and centroids reproduced
the classifications, numerical errors and paired contrasts in 80 batches.
A separate check refitted the first pair of each cell through the OT-054
analysis boundary after masking. All 221,364 individual visit fits agreed
on totals and minimum rates, and 73,788 centroids agreed with Simpson
integration. These checks are internal. Independent researcher replication
is pending.

| Local evidence | SHA-256 |
| --- | --- |
| Design text | `15ec99ab158378de2b4c2d6986aab2f08219fdeb266dad64d68cee876232dadd` |
| Plan and ordered IDs | `7fb699849e5ddc4541a44daed0b65be6b51dbe7528435baf8fe7a5de34c804f6` |
| Input manifest | `389346bef950e353f8901b2717bcdcef0f21decc5c50cd89e1fe0adc3cd0306c` |
| Batch receipt | `1fd1eeb05402fff82ad60c1c1d4f396b87d4c99d97c8826741f629df6bfcd74e` |

### Aggregate tables

- {download}`Schedule comparison <tables/ot068-timing-designs.csv>` gives
  the design margin and historical change in pmol, fractions across
  matched cases and the pass indicator. Schedule names list additions.
  The dense reference has 17 readings.
- {download}`Noiseless search <tables/ot068-timing-search.csv>` lists
  the 9 single additions, 30 pairs and 45 triples ranked within draw count.
  The selected schedule minimizes the span between minimum and maximum
  reconstruction errors on the 81 design curves.
- {download}`Noiseless controls <tables/ot068-timing-controls.csv>` gives
  one control per schedule and cell. The n column refers to the associated
  repeated experiment.
- {download}`Cell outcomes <tables/ot068-timing-outcomes.csv>` gives
  counts, nominal paired-change bias, mean absolute error and root mean
  squared error in pmol. The minutes column gives true timing change.
  Unknown denotes an unresolved interval. Correct counts refer to nonzero
  truth, false counts include wrong signs, and separated counts successful
  joint classifications. Margin columns apply only the sensitivity margin.
- {download}`Paired contrasts <tables/ot068-timing-contrasts.csv>` gives
  event rates, discordant counts, schedule-minus-base differences and
  Monte Carlo standard errors as fractions. Cells are numbered from zero.
