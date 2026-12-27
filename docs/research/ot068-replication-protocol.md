# OT-068 — Independent synthetic series and timing check

**Prospective design, 27 December 2026.** This internal replication follows
the [sampling study](ot068-mmtt-timing.md) at `6b59dc9`. Freeze this design
before simulation. Reuse the unchanged OT-054 amount rule. Test whether a
kinetic correction separates timing from shape and whether an extra reading
can detect a violated end condition. No participant records or treatment
inference enter this study. Independence here means new pairs and
noise streams. Curve K reuses the normalized shape of a design template
from the earlier search (center 78, half-width 21). The kinetic
model, project and analysts are shared.

## Reference cases

Begin at equilibrium under 62 pmol/min. Use the same nominal rates and
volume as [OT-068A](ot068a-mmtt-method-protocol.md). Generate each
concentration by analytic ramp superposition using 50-digit decimal
arithmetic. Each component is a triangle of additional secretion in
minutes (start, apex, end). Weights specify shares of the 1,500 pmol
incremental area. Reference timing is its first moment divided by area,
the weighted mean of the three coordinates per triangle. The reference
amount at the first visit is 8,940 pmol, including basal secretion.

| Code | Triangles | Area weights | Center (min) |
| --- | --- | --- | ---: |
| A | (6, 21, 39) | 1 | 22 |
| B | (31, 46, 64) | 1 | 47 |
| C | (67, 88, 115) | 1 | 90 |
| D | (40, 61, 88) | 1 | 63 |
| E | (11, 23, 35) and (57, 75, 93) | 1/4, 3/4 | 62 |
| F | (24, 36, 48) and (70, 88, 106) | 1/4, 3/4 | 75 |
| G | (29, 49, 66) | 1 | 48 |
| H | (61, 79, 118) | 1 | 86 |
| I | (35, 62, 89) | 1 | 62 |
| J | (18, 30, 42) and (90, 102, 114) | 3/4, 1/4 | 48 |
| K | (57, 78, 99) | 1 | 78 |
| L | (20, 36, 52) and (69, 92, 115) | 1/4, 3/4 | 78 |

Run 256 pairs per matched cell in this order. The first letter denotes
the first visit and the second denotes the follow-up.

1. Repeat AA, then equal-area shifts AB, CD, EF and GH.
2. Equal-area changes of shape with fixed center IE, GJ and KL.
3. Amount only GG at −72, +72, −360 and +360 pmol.
4. Combined AB and CD, each at −360 then +360 pmol.

Changes scale only the follow-up increment. Run six additional cells of
128 GG pairs with the same true 0–120 amounts and timing. Change only
the follow-up. In order, add an extra triangle (121, 135, 149) of area
360 pmol, add one (151, 165, 179) of area 360 pmol, raise generator k3
by 20% and re-equilibrate, raise all measured concentrations by 5%
before noise, raise only the minute-zero reading by 10 pmol/L before
noise, then combine the early extra triangle with the higher k3.
Keep these diagnostic cells separate from selection.

## Shared measurements

Assign consecutive IDs r0000 through r4863. Use outer seed 6804 and
inner seed 117 with the OT-068A keyed Gaussian procedure and 128 inner
draws. Retain the paired offset SD of 1 and independent SD of 2 pmol/L.
Use floating-point minutes and visit IDs before and after. Keep the
same values and perturbations wherever schedules share times. Glucose
context is fixed at 5.5 mmol/L. Require finite values at or above the
fixture quantification limit of 20 pmol/L for C-peptide.

Run the six original draws at 0, 15, 30, 60, 90 and 120, the nine
quarter-hour draws, and the 17 draws spaced 7.5 minutes apart. Mask
before fitting. Neither amount nor timing may use the separate
minute-150 measurement. Keep nominal, volume times 1.2 and initial
peripheral factor 0.75 for the amount decision. Use nominal kinetics
for both timing measures and the late diagnostic.

## Timing and endpoint check

For the measured minute-zero concentration C₀ define basal input
`q₀ = k3 V C₀`, central excess `x = V (C − C₀)` and peripheral excess
`y = Y − (k1/k2) V C₀`. Assume initial equilibrium. Let T be 120 minutes,
I the integral of x and J the integral of t x over the window. Compute
both exactly on the linear concentration interpolant. Compare the
previous proxy J/I with the signed excess secretion centroid M₁/M₀.
For `u = q − q₀`, mass balance gives `u = x′ + y′ + k3 x` and
`y′ = k1 x − k2 y`. Integration by parts gives

```text
M₀ = x(T) + y(T) + k3 I
M₁ = T [x(T) + y(T)] − (1 + k1/k2) I + y(T)/k2 + k3 J
```

Check M₀ against nominal OT-054 total minus T q₀. Preserve signed
excursions. Withhold a centroid if its denominator is nonpositive,
its estimate lies outside the window or the nominal fit fails.

For the follow-up only, propagate the nominal fitted end state another
30 minutes assuming a return to q₀. With A the OT-054 two-pool matrix,
predict `C₀ + [exp(30 A) (x(T), y(T))ᵀ]₁/V`. Compute observed minus
predicted concentration, propagating error in the extra reading and
the entire fit including C₀. A residual interval excluding zero signals
incompatibility with the joint model. A later input or compensating
errors can escape detection. Do not assign a mechanism from this flag.

## Decisions and controls

For each nominal timing change, each amount variant change and the
follow-up residual, use the same paired draws and central 95% interpolated
quantiles as OT-054. Require the point and every draw to be valid. A
strictly positive or negative interval resolves a sign. Apply OT-054's
three-variant rule to amount. Report failures, unresolved results and
assumption dependence over all intended pairs. Report signed bias, mean
absolute error and availability. Joint success requires correct signs
for changed targets and unresolved intervals for unchanged ones.
Assumption dependence cannot count as success.

Availability requires a valid point and all draws for each indicated
measure. For amount, all three variants must be available. The original
schedule screen uses joint amount and proxy availability. It remains a
prerequisite for either timing measure. Score the late check separately.

- Replicate the previous screens on matched cells. Require at most 10%
  false amount directions in each null cell, at least 90% correct proxy
  timing on each of the four shifts, at least 90% correct amount on each
  ±360 cell and at least 99% joint availability in each cell.
- For either timing measure to merit more testing on a grid passing
  the original screen, also require at most
  10% false timing in every fixed-center cell, at least 90% correct
  timing in every changed-center cell, at least 99% joint amount and
  timing availability per cell and at least 80% joint success in every
  matched cell except ±72.
  The latter allows up to two 10% error fractions. Prefer fewer draws
  among passing designs. Compare both measures on the same pairs.
- Consider minute 150 as a research diagnostic only if it detects at
  least 90% of isolated early extra pulses as positive, with no more
  than 10% two-sided false alarms in each matched cell and at least
  99% residual availability in each of the 22 cells.
  Report the other stresses separately. No flags are used to improve
  primary performance retrospectively.

These are descriptive engineering choices. Use unrounded counts,
Monte Carlo standard errors for proportions and paired contrasts,
and one-sided 95% binomial upper bounds for zero counts. Report the
small-change results separately. Avoid any new tuning on this series.

Check truth and endpoint propagation against independent numerical
integration. Check moment identities, a constant input with undefined
timing, opposite directions, a failed draw and isolation of minute 150.
Use the earlier relative tolerance `1e-8 × max(1, |reference|)` for
numerical identities and tenfold tighter forward step refinement.
Preserve the plan, input hashes, first attempts and replayable results
outside Git. Independently recount outcomes before interpretation.
