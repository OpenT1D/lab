# OT-067/068 — Paired MMTT question, source and method decision

**Original decision, 22 November 2026.** The initial selection was one
within-person secretion question, TrialNet TN05 v2 CSV as the preferred
source and the existing OpenT1D paired estimator for synthetic rehearsal.
The [18 October OT-053 NARROW decision](ot053-mmtt-feasibility.md) remains the
historical feasibility record and sets the synthetic evidence boundary.

**TN05 review, 26 December 2026.** Retain screening and month 12 as candidate
visits. [Published coverage](#what-the-published-analyses-establish) supports
the first two hours at both visits in a small placebo cohort.
The [form and timing review](tn05-v2-csv-field-mapping.md#resolving-the-two-collection-dates)
still finds no documented route from the listed CSV columns to actual
meal-relative minutes. Defer conversion and empirical estimation.

**Source priority after comparison, 26 December 2026.** Investigate
[TN02 v2 first](#which-source-to-check-next). It has a larger documented
adult control subgroup than TN05 and named draw clocks. TN05 remains the
reference for the original question. No source has established usable paired
records or project authorization. Keep the existing estimator for synthetic
work and [compare methods on known inputs](#how-to-compare-secretion-methods).

**TN02 review, 28 December 2026.** The [v2 field audit](tn02-v2-csv-field-mapping.md)
confirms separate start and draw fields and supports a two-hour month 12
test. Public evidence leaves the meal anchor, result-to-draw mapping
and usable adult pair count unresolved. Keep conversion on hold.

## Research question and estimand

The intended analyst works on beta-cell preservation with a secretion modeller
and an assay specialist. Researcher participation and independent review are
unconfirmed. For an adult aged 18 or older at the pre-treatment baseline, with
recent-onset stage 3 type 1 diabetes and documented residual secretion, ask
whether the direction of change between the designated baseline and 12-month
standardized mixed-meal tolerance tests (MMTTs) holds across prespecified
assumptions. For TN05, propose adults assigned to placebo to keep one trial
context. Eligibility, visit windows and arm linkage require review before
freezing. Account for all screened people, intended visits and exclusion
reasons in the restricted coverage report, including missing or unusable
pairs. Record any gaps between the screening roster and the authorized data.

For each visit and assumption set, estimate whole-body endogenous insulin
secretion rate `q(t)` in pmol/min from C-peptide, assuming equimolar appearance.
The visit total `S = integral of q(t) from 0 to 120 min` includes basal secretion.
The estimand is each person's `S_12_month - S_baseline` in pmol, with no body
size, glucose, duration or baseline normalization. Report C-peptide AUC and
AUC/120, measured traces, fasting glucose and glucose AUC as separate references
and context. The scope is a descriptive paired assessment of response under
the two meals. Cohort effects, treatment contrasts and clinical interpretation
are outside this question.

In the synthetic rehearsal, a direction is consistent if every required
variant's conditional interval is wholly on the same side of zero. Complete
variants that disagree with at least one resolved direction are assumption-dependent.
An all-unresolved result or any required failure is insufficiently determined.
Before empirical evaluation, justify clearance, distribution volume, fasting
initial state, assay error, censoring and within-person error dependence across
visits. Freeze interpretation and any meaningful-change margin with domain
review. Glucose exposure, medication and renal changes can affect interpretation.
The rehearsal uses fixed supplied kinetics and invented measurement error.
[Endpoint conventions and synthetic decision rule](../observation-analysis.md#conditional-uncertainty-and-interpretation)

## Source and minimum crosswalk

The [TN05 v2 CSV field mapping](tn05-v2-csv-field-mapping.md) records the
follow-up audit of linkage, timing, units and censoring metadata.

The production NIDDK-CR catalogue was retrieved on 22 November 2026. TN05
Version 2 (DOI `10.58020/1bv7-0y43`) is available for controlled request for
T1D and related complications. The trial enrolled across pediatric and adult
ages soon after diagnosis. Its paper describes four-hour MMTTs at baseline
and one year, with a C-peptide concentration AUC mean over the first two hours
as the primary outcome. The protocol places the screening MMTT before
randomization. The historical integrity script uses `Screening` and
`52 weeks` for `PEP120`, which is a lead for locating the two tests.
Confirm that the pre-randomization test supplies the analytic baseline and
verify both visit windows against the release. Published totals and catalogue
counts supply no usable adult placebo-pair count.
[Production catalogue](https://repository.niddk.nih.gov/study/76),
[DataCite DOI metadata](https://api.datacite.org/dois/10.58020/1bv7-0y43),
[trial paper, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6410357/),
[TN05 protocol, §5.6 and Appendix A](https://repository.niddk.nih.gov/media/studies/tn05-anticd20/tn05_protocol.pdf),
[integrity check, pp. 17–18](https://repository.niddk.nih.gov/media/studies/tn05-anticd20/tn05_dataset_integrity_check.pdf)

The catalogue lists both CSV and SAS exports. Its CSV column metadata for
Research Labs agrees with the 12 variables in the public SAS dictionary on
page 67. The public lab workbook describes labels across three TrialNet
studies. The catalogue, dictionary and workbook document a candidate structure
and code meanings. The crosswalk below records what remains to establish for
the requestable CSV.
[TN05 dictionary](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Data%20Dictionary.pdf),
[lab label workbook](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TrialNet%20Lab%20Value%20Labels-TN01_TN02_TN05%2020120202.xlsx)

| Required mapping | Public metadata | Evidence still needed |
| --- | --- | --- |
| Participant, arm and ordered visit | `MaskID`, `Visit`, `Date_of_Draw`; RIT01 screening age and MMTT date; participant treatment table lists `TreatmentName` and `Randomization_Date`; RIT12 has four-hour MMTT flags and dates. | Verify pseudonym scope and join cardinality, randomized assignment versus received treatment, pre-treatment baseline and 12-month labels and windows. Retain intended visits and missed-visit reasons from RIT16 where linked. |
| Challenge, specimen and analyte | Research Labs lists `event_title`, `SPEC_NAME`, `SampleMaskID` and `TEST_NAME`. The workbook labels four-hour MMTT `PEP0`/`GLU0` through `PEP120`/`GLU120`; codes recur across different challenge types. | Identify one challenge instance per selected visit, unique specimen/result keys and the documented link for glucose and C-peptide from that test. A shared analyte code or date cannot establish the match. |
| Actual collection time | `Date_of_Draw` is date-formatted. The labels encode nominal minutes. The published sampling design includes −10, 0, 15, 30, 60, 90 and 120 minutes. | Find actual elapsed minutes or meal-start and sample clocks and keep nominal times and result-report dates separate. The synthetic importer requires measured 0 and 120 minutes without relabeling, rounding or extrapolation. An empirical timing rule needs separate review. Use −10 for fasting context and keep samples after 120 outside the endpoint. |
| Result, units, assay and status | `RESULT` and `OUTCOME` are character fields in the SAS dictionary. The paper reports its AUC mean in pmol/mL. A related TN05 analysis reports substituting the assay LOQ for non-measurable values when computing AUC. | Verify raw result syntax, per-analyte units, specimen matrix, platform/calibration, assay era or batch, LOD/LOQ, precision and how noncollection, missingness, censoring and any prior substitution are encoded. Preserve original tokens and use versioned conversions to glucose mmol/L and C-peptide nmol/L at synthetic import (pmol/L in the estimator). |
| Visit and measurement context | RIT01/RIT02 cover demographics and diagnosis; RIT11/RIT12 list body size; RIT09/RIT10 and RIT21 cover diabetes management, medication and deviations. The lab workbook includes chemistry creatinine `CREA`. | Verify age at baseline, sex, visit-specific body size and dated renal measurements with units. Link meal formulation, dose, completion and fasting, peri-test insulin/medications and deviations to each test. General management summaries alone cannot establish insulin timing. |

[TN05 catalogue field metadata](https://repository.niddk.nih.gov/study/76),
[Lachin et al., Methods and Procedures](https://pmc.ncbi.nlm.nih.gov/articles/PMC3213096/)

### What the published analyses establish

**Population.** Start from randomized assignment for the proposed question.
[Pescovitz et al., Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6410357/)
report 30 randomized placebo participants (median age 14, range 9–38).
Across both arms, 87 were randomized, 81 entered the predefined
intention-to-treat cohort and 78 contributed to the primary analysis.
[Lachin et al., Methods and Procedures and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3213096/)
describe 29 placebo participants in that cohort but use 30 placebo
participants who completed the 12-month examination, including one whose
infusions were halted. Keep assignment, treatment received, trial analysis
membership and paired eligibility separate.

**Coverage.** Lachin et al. report that **9 of 30** anti-CD20 controls
were aged 18 or older (Table 1). All 30 contributed two-hour MMTT data at
both baseline and month 12. Two hours describes the analysis window
within the scheduled four-hour tests. Retain the four-hour specimen labels.
The table cannot establish age on the screening draw date or complete,
linked, timed glucose and C-peptide profiles in v2. Plan for a small cohort
and assess feasibility before allocating participants to separate sets.

**Measurement.** The [protocol, §8.1](https://repository.niddk.nih.gov/media/studies/tn05-anticd20/tn05_protocol.pdf)
specifies trapezoidal C-peptide AUC divided by 120 and compares arms by
ANCOVA on log(mean + 1), adjusting for gender, baseline age and the
transformed baseline response. The [integrity report, pp. 5, 7 and 17–18](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20DSIC/DSIC_TrialNet-05%20Rituximab_final.pdf)
says the original analysis datasets were unavailable to its authors.
Table 1 lists `PEP120` beside mean AUC but marks the calculation as absent.
The script retains only participant, test, visit and numeric result before reshaping.
The [lab workbook](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TrialNet%20Lab%20Value%20Labels-TN01_TN02_TN05%2020120202.xlsx)
defines that code as a single timed concentration. Neither that value nor
the published AUC mean recovers the trajectory. Published analyses also
[handled low values differently](tn05-v2-csv-field-mapping.md#units-assay-and-censoring).

**Method.** In the [synthetic estimator](../observation-analysis.md),
secretion equals the change in both compartments' combined C-peptide
inventory plus irreversible elimination. Two profiles with equal AUC can
have different endpoint inventories and hence different secretion totals.
[Van Cauter et al.](https://pubmed.ncbi.nlm.nih.gov/1551497/) compared
individual and standard C-peptide kinetics. Their work offers a reference
for reviewing parameter selection. It does not establish that the fixed
synthetic parameters preserve the direction of individual TN05 changes.
Review paired sensitivity to clearance and initial conditions before
interpreting a sign, even if concentration AUC can be reproduced.

### Controlled access

The [TN05 use limitation](https://repository.niddk.nih.gov/study/76)
restricts research to type 1 diabetes and related complications. For data
access the [NIDDK-CR FAQ](https://repository.niddk.nih.gov/faq) requires an
institutional email and a permanent principal investigator (PI) with
oversight responsibility and professor-equivalent or senior scientist
credentials. An application requires a project description, analysis plan
with security safeguards, public research use statement and project-specific
IRB or ethics determination naming the PI. Both the PI and a separate
authorized institutional official sign the agreement. External collaborators
with access and their officials sign secondary agreements. Continued access
requires annual progress review and agreement renewal.

Adding an unapproved outside linkage requires a modification.
The FAQ cautions that internal
specimen linkage keys are normally withheld. It describes tailored links
for approved specimen or cross-repository uses. This offers no assurance of
access to RIT99M4 clocks. Verify that the authorized release and any approved
linkage material support each proposed join.

**Reporting feasibility.** The [March 2026 sample agreement, §§5 and 8](https://repository.niddk.nih.gov/public/NIDDKCR_+Data+and+Resources+Use+Agreement.pdf#page=7)
restricts transfers and derivatives. Keep individual traces, exclusions
and reconstructible reports within the approved team and environment.
For disclosure, the sample requires aggregation to at least ten individuals
per cell (and five providers or facilities where applicable) unless NIDDK
explicitly approves an exception. A cell covering the nine adults in the
published subgroup would fall below ten. Assess what can be reported before
proceeding. Apply this threshold to disclosure only.
The sample requires submission to NIDDK-CR for review at least 30 days
before publication submission or public disclosure, attribution, a data
availability statement and deposit of generated materials as directed.
Any executed project agreement governs actual use.

Dataset access, a project-specific ethics determination, an executed use
agreement and an approved storage/execution location are unconfirmed. A future
authorized custodian would need to verify the delivered release identity,
tables and immutable references, linkage permissions, retention and permitted
derived outputs. They would audit the adult placebo roster and paired coverage
by visit, required time, analyte, assay, context and exclusion reason. Precision
and feasible participant-disjoint development/evaluation allocations depend on
that audit. This decision uses public documentation only.
[NIDDK-CR requestor FAQ](https://repository.niddk.nih.gov/faq),
[project data and provenance guide](data.md)

## Which source to check next

This targeted comparison holds the adult population, pretreatment test,
month 12 and within-person 0–120 minute outcome fixed. Keep placebo groups
separate. Counts refer to different age bands and analysis populations.
None counts pairs passing the proposed timing, assay and context checks.

| Candidate | Public evidence | Decision |
| --- | --- | --- |
| [TN02 v2](https://repository.niddk.nih.gov/study/75) | The historical integrity report places 15 of 42 double-placebo controls in the 20–46 age band. Both relevant specimen forms have start and draw clocks. | First choice for further metadata work. Resolve the visit codes, start event, specimen mapping and assignment history below. |
| [TN05 v2](tn05-v2-csv-field-mapping.md) | Nine of 30 controls were ≥18 in the published cohort. Both visits have two-hour analysis coverage. The documented CSV fields supply dates and nominal slots. | Reconsider if a release-specific RIT99M4 linkage or equivalent elapsed times become available. |
| [Imatinib trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8494464/) | Adults aged 18–45 at screening, 22 assigned placebo and one placebo withdrawal before the 12-month assessment. [Protocol v8, Appendices 1–2](https://cdn.clinicaltrials.gov/large-docs/75/NCT01781975/Prot_SAP_000.pdf#page=79) schedules four-hour tests at visits −1 and 9 with separate glucose and C-peptide tubes. [Week 52 registry results](https://clinicaltrials.gov/study/NCT01781975?tab=results) report the two-hour mean in nmol/L. | Strong adult alternative. The article describes investigator-mediated sharing. The published denominator and schedule leave actual clocks, specimen keys, raw units, censoring and current access unverified. |
| [TN08 v1](https://repository.niddk.nih.gov/study/78) and [TN09 v1](https://repository.niddk.nih.gov/study/79) | [TN08](https://pmc.ncbi.nlm.nih.gov/articles/PMC3580128/) included 48 alum-only controls and [TN09](https://pmc.ncbi.nlm.nih.gov/articles/PMC3462593/) included 35 placebo controls across ages. Both NIDDK releases allow controlled requests for T1D and related complications. | Lower priority. Research Labs lists `MaskID`, `Visit`, `SampleMaskID`, `Date_of_Draw`, `RESULT` and `ResultType`. We found no documented meal-relative clocks, explicit raw units or quantification limits in those listings. |

The [six-trial metabolic analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC11294635/)
used both glucose and C-peptide at 0, 30, 60, 90 and 120 minutes, including
baseline and month 12 comparisons. This supports joint measurement in
TrialNet. It cannot establish release of linked draws, coverage at 15 minutes
or actual elapsed times. For imatinib, the registry lists 22 placebo
participants for the primary outcome, while the article requires a measured
one-year value and reports a withdrawal before that assessment. Reconcile
these denominators before counting pairs. Figure 4b reports group means of
two-hour secretion AUC, which cannot recover individual changes.

Two other studies show why the schedule and clock must be checked together.

- [CCFZ533X2207](https://clinicaltrials.gov/study/NCT04129528) includes week 52
  but only [three adults among 15 placebo participants](https://www.clinicaltrialsregister.eu/ctr-search/trial/2018-004553-25/results).
  The [protocol, §8.2.1](https://cdn.clinicaltrials.gov/large-docs/28/NCT04129528/Prot_000.pdf#page=89)
  anchors glucose and C-peptide sampling to the start of the drink. The
  [analysis plan, §6.1.1](https://cdn.clinicaltrials.gov/large-docs/28/NCT04129528/SAP_001.pdf#page=11)
  refers to completion, averages −10 and 0, uses actual intervals and
  truncates longer profiles. The resulting AUC cannot resolve that discrepancy.
- [NN9828-4150](https://clinicaltrials.gov/study/NCT02443155) enrolled adults
  aged 18–45 with 77 starting placebo. Its [protocol, §8.3.1](https://cdn.clinicaltrials.gov/large-docs/55/NCT02443155/Prot_000.pdf#page=56)
  explicitly requests actual meal start, stop, volume and draw times.
  The [analysis plan, §2.3](https://cdn.clinicaltrials.gov/large-docs/55/NCT02443155/SAP_001.pdf#page=15)
  uses week 54 and allows imputation for interrupted tests. Use this as a
  reference for recording clocks. A week 54 comparison would require its
  own question. Neither sponsor protocol proves release of the original
  measurements or access for this project.

### TN02 linkage and timing

[NIDDK-CR](https://repository.niddk.nih.gov/study/75) lists TN02 version 2
(DOI `10.58020/jg1j-3648`) for controlled request for type 1 diabetes and
related complications. Apply the [access and reporting review](#controlled-access)
to a specific project. The [CSV and form comparison](tn02-v2-csv-field-mapping.md#which-tests-belong-together)
updates the following checks and explains why shared identifiers alone
cannot assign a result to its draw.

1. **Identify the cohort.** The [integrity report, pp. 7–10 and 16–21](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20DSIC/DSIC_TrialNet%20TN-02_v1.0.pdf#page=16)
   describes `M03PATRND` as a randomization indicator. Its script joins
   `M03RNDNM` to `RandomizationNumber` and identifies placebo on both
   `MMF` and `DZB`. It excludes 12 of 126 for a randomization error
   using `RNDERR`, absent from the reviewed v2 CSV column lists. Verify
   how the release represents this error. Preserve assignment and treatment
   received separately. Pages 20–21 group `M01AGE` into 8–19 and 20–46,
   leaving the count aged 18–19 unknown. The report notes discrepancies
   with published age counts. Recheck age on the baseline test date.
   [Lachin's Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3213096/)
   reports 50 adults among 126 and 122 participants with two-hour MMTT
   data at month 12 across all arms.
   Neither count is specific to double placebo.
2. **Select the tests.** The [protocol, PDF pp. 26–28](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/RTI_01TN02ProtocolVersion2.1%2011Feb08.pdf#page=26)
   and [Gottlieb et al., Laboratory assessments](https://pmc.ncbi.nlm.nih.gov/articles/PMC2845036/)
   support the first two hours of a four-hour screening test (week −1b)
   and a two-hour month 12 test. Week 0 has a separate baseline C-peptide
   draw. The trial's primary comparison was at two years.
   [MMF99M4](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Forms/MMF99M4.pdf)
   offers code 1 for screening and 18 for month 12, while
   [MMF99M2](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Forms/MMF99M2.pdf)
   offers 17 for month 12. Check form version, visit, date and MMF06
   follow-up flags together. Adjudicate multiple candidates, including
   confirmatory and masking repeats described in protocol §5.2.6. Never
   select a visit by a bare numeric code or the more complete profile.
3. **Establish elapsed minutes.** The [field labels](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/Protocol_2.Data%20Dictionary.rtf)
   and [SAS dictionary, pp. 41–44](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/TN02_Data%20Dictionary.pdf#page=41)
   distinguish `MM4START` and `MM2START` from draw clocks such as
   `MM4TIME0` and `MM2TIME120`. Both forms ask for a 24-hour test start
   and draw times to the minute at −10, 0, 15, 30, 60, 90 and 120.
   Verify that start means first sip and that clocks survive masking with
   known precision. A pre-drink zero draw need not coincide with that start.
   Check dose, completion, deviations and actual endpoints at both visits.
4. **Link results.** `MM4GLUC120` and `MM4CPEP120`, for example, indicate
   collection. Concentrations require a separate laboratory link. The
   [lab dictionary, p. 49](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/TN02_Data%20Dictionary.pdf#page=49)
   gives `Sample_MaskID` a character length of 8 versus 20 on transmittals.
   Verify identifier scope and grain before matching. Never truncate to fit.
   Corroborate `MaskID`, `VISITNO`, `SAMCOLDT`, specimen and analyte,
   retaining QC samples, duplicates and unmatched results for review.
   Reconcile `RESULT`, `RESULTVALUE`, `RESCOMM` and `REFRANGE` against
   documented units, status codes and assay limits. Gottlieb et al. report
   a Tosoh 600 II for C-peptide and an AUC mean in pmol/mL. The broader
   [TrialNet analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6518395/)
   reports a different analyzer. Require assay attribution by visit.
   The integrity report found duplicate lab records and did not reconstruct
   C-peptide AUC. Its duplicate deletion rule needs independent justification.

## How to compare secretion methods

Retain OT-054 as the synthetic baseline. Compare the same whole-body
amount, including basal secretion, at each visit before comparing the
signed change. Keep glucose exposure visible even for methods using only
C-peptide to estimate secretion.

| Approach | Relevant evidence | Proposed use and limitation |
| --- | --- | --- |
| Regularized deconvolution | [Sparacino and Cobelli](https://pubmed.ncbi.nlm.nih.gov/8849464/) estimate the secretion input from unevenly sampled C-peptide, accounting for measurement and kinetic uncertainty. Their application used an intravenous glucose stimulus. | First independent numerical comparison. Adapt the input regularization to the same two-compartment kinetics and initial state as OT-054 to isolate the reconstruction assumption. Prespecify smoothing without looking at evaluation pairs. If fitting increments above constant basal rate, restore the basal amount over 120 minutes exactly once. |
| Glucose-dependent secretion model | [Gitelman et al., Methods and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10450822/) analyzed 266 placebo participants from ten recent-onset trials. Their model combines a glucose dose response, time-varying potentiation and a response to glucose rate of change with C-peptide deconvolution. | Second comparison with disease-specific precedent. Verify basal inclusion and fitting window before using the two-hour secretion AUC. Convert nmol/m² to pmol by multiplying by visit-specific body surface area in m² and 1,000 before differencing. Glucose sensitivity is a separate endpoint. Shared kinetic assumptions can produce correlated errors. |

[Hovorka et al.](https://pubmed.ncbi.nlm.nih.gov/9628272/) compared estimates
with known C-peptide infusions over 240 minutes in healthy participants and
people with type 2 diabetes. That design motivates a known-input test.
Its accuracy estimates cannot set a tolerance for paired 120-minute T1D
measurements.

**First method study.** The [OT-068A protocol](ot068a-mmtt-method-protocol.md)
specifies the proposed comparator, known inputs and decision rules.
Use independently generated synthetic pairs with
known secretion totals, equal totals with different peak timing, small
increases and decreases, and a no-change control. Follow the
[connected synthetic study](connected-synthetic-study.md) for existing
forward and inverse checks. Give both methods the same observed times
through minute 120 and withhold later draws. Separate reconstruction
error under matched kinetics from visit-specific clearance changes, assay
drift, delayed draws and censoring. For fixed concentrations and rates,
the [current mass balance](../observation-analysis.md) scales both totals
linearly with a common positive volume factor. That change alone cannot
reverse the sign of a valid difference. Report errors in both totals and
their difference, wrong directions, unresolved cases and failures over
all intended pairs. Freeze comparison rules and hold out entire pairs
before evaluation. The subsequent [OT-068C comparison](ot068c-mmtt-results.md)
found lower mean absolute error in paired change with regularization but
more false directions on repeated inputs.
Keep OT-054 for synthetic work. The [schedule study](ot068-mmtt-timing.md)
and [replication](ot068-replication-results.md) found that nine readings
reduced false amount directions. Only the corrected timing measure with
17 readings passed the stricter joint criteria. Neither dense grid has
established coverage in the reviewed sources. The original question and
requirements for measured data remain open.

## Reuse and next step

Use the repository-provided CSV with a standard CSV reader once the export's
encoding, headers, keys and value codes are documented. R's `haven::read_sas`
is an existing extraction option if SAS is needed to check formats or labels
lost in CSV. Select a bridge to CDISC SDTM only if a consuming workflow needs
it and the source semantics are established.
[Python CSV reader](https://docs.python.org/3.12/library/csv.html),
[haven SAS reader](https://haven.tidyverse.org/reference/read_sas.html),
[CDISC SDTM](https://www.cdisc.org/standards/foundational/sdtm)

Reuse the OT-054 fixed-kinetic, two-compartment estimator with piecewise-linear
concentration and full interval mass balance, plus its frozen plans, retained
failures and report reconstruction. Use the existing OT-056 paired
same-estimator notebook as the product baseline. Give it the same source
mapping, cases, variants and reporting requirements. Compare correctness,
preparation and repeat effort, assistance and whether a second analyst can
reopen the report. The OT-053 pinned R `insulin.secretion` audit remains a
method comparator lead pending independent full-window, native execution and
licensing review. Its midpoint linear output needs endpoint reconciliation
before numerical comparison.
[Estimator and synthetic input contract](../observation-analysis.md),
[OT-056 notebook and rehearsal](ot056-researcher-pilot.md#controlled-task-1-execution),
[OT-053 method audit](ot053-mmtt-feasibility.md#method-and-reuse-audit)

**Resolve timing first.** For TN02, prioritize a [release-specific
specification or worked example](tn02-v2-csv-field-mapping.md#decision-and-next-evidence)
linking each designated test to meal start, draw, analyte, result and
quality-control status. Stop if the start event or masked joins cannot be
established. Check the imatinib study next under the same requirements.
Keep TN05 conditional on evidence for RIT99M4 or equivalent elapsed times.
A nominal-time concentration analysis would require a separate question and
protocol. It cannot answer the selected secretion question.

A first converter needs a versioned CSV schema supported by authoritative
metadata or a permitted
metadata-only example. Confirm the table set, join and rejection rules,
challenge and actual-time encoding, value/censor codes, unit mappings and
permission to publish the fixture.
For a TN05 converter, use invented TN05-shaped CSVs with one clean pair,
known totals and an independent expected mapping. Include counterexamples
for duplicate or conflicting results, ambiguous
challenge/visit matches, missing visits or endpoints, censored values and wrong
or undeclared scales. Preserve source rows and dispositions. Require explicit
replicate handling, visible exclusions, no silent zero/LOQ substitution, and
exact unit checks with scale-equivalent controls such as 1 pmol/mL = 1 nmol/L.
Rerunning the same frozen export and mapping must regenerate the same normalized
observations and result payload. A row-reordered export with equivalent
observations must preserve the scientific payload while retaining its own
byte digest. Version mapping changes separately.

Technical acceptance is repeatable synthetic intake, analysis and reconstruction
through the existing project and result services. Empirical acceptance requires
authorized access, usable pairs and a separately qualified, scientifically
reviewed measured-data protocol and method. Independent user acceptance requires
observed sessions with an intended analyst and a separate result recipient.
Each remains open for this source-to-study route.
