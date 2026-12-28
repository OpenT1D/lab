# OT-067 — Can TN02 v2 link each result to its draw time?

**Public metadata review, 28 December 2026.** TN02 v2 lists separate
start and draw clocks for both candidate mixed-meal tolerance tests
(MMTTs). It also lists laboratory results and two identifiers shared
with the specimen forms. **Whether the released values can be linked
unambiguously to actual meal-relative minutes at both visits remains
unknown.** The number of usable adult double-placebo pairs is unknown too.

Keep TN02 as the first lead for the [paired secretion question](ot067-068-mmtt-data-decision.md#research-question-and-estimand).
Defer conversion and empirical estimation. The next decision depends on
a documented way to map a lab result to a specific test, sample time
and analyte, and a definition of when the meal clock started.

## What the release lists

The [NIDDK-CR catalogue](https://repository.niddk.nih.gov/study/75)
identifies version 2, updated 24 February 2021, DOI `10.58020/jg1j-3648`.
The [archive guide, Table 1](https://repository.niddk.nih.gov/public/study_document/TN02-V2/tn02_roadmap.pdf#page=2)
maps forms to historical SAS files. The counts below come from the
catalogue's CSV metadata. A record can represent a form or a laboratory
result. Counts across tables cannot be combined into a participant count.

| Table | Records | Columns | Role |
| --- | ---: | ---: | --- |
| MMF01 | 228 | 112 | Screening information including `M01AGE` |
| MMF03 | 135 | 42 | Eligibility, randomization indicator and numbers |
| Randomization list | 1,080 | 4 | Allocation codes, no `MaskID` |
| MMF06 | 1,548 | 154 | Follow-up date, visit and test flags |
| MMF99M4 | 299 | 61 | Four-hour transmittals, 11 scheduled draws each |
| MMF99M2 | 580 | 45 | Two-hour transmittals, 7 scheduled draws each |
| Laboratory results | 72,067 | 27 | Results across tests and analytes |

To repeat the metadata check, select the CSV entry for each dataset,
split its published variable list at semicolons and compare distinct
names with the declared column count. All 37 lists agreed, with 1,046
column entries in total. The two MMTT lists and the lab list matched
the names and order in the [SAS dictionary, PDF pp. 41–44 and 49](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/TN02_Data%20Dictionary.pdf#page=41).
The semicolons describe the catalogue lists only. CSV serialization,
missing values, populated clocks and linkage rates were never inspected.

Intersecting the lab names with the union of the other 36 lists yielded
only `MaskID` and `Sample_MaskID`. They appear in 36 and 16 lists
respectively, counting the lab itself. Identically named columns suggest
a possible join. Differently named fields may also correspond. Neither
their scope nor uniqueness follows from this comparison.

## Which tests belong together?

- **Screening.** Use the week −1b four-hour test as the candidate
  pretreatment challenge. [MMF99M4, A1–2](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Forms/MMF99M4.pdf)
  gives code 1. The [specimen schedule, note X1](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/specimen%20collection.pdf#page=1)
  separates this test from other screening samples. The [protocol, PDF p. 15](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/RTI_01TN02ProtocolVersion2.1%2011Feb08.pdf#page=15)
  allows a combined visit for travel reasons. Requiring either equal
  or different dates could discard legitimate candidates. The separate
  week 0 basal C-peptide sample cannot replace the MMTT zero draw.
- **Month 12.** The [protocol, PDF pp. 26–28](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/RTI_01TN02ProtocolVersion2.1%2011Feb08.pdf#page=26),
  [MMF06, A2 and N6–7](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Forms/MMF06%20rev%20100105.pdf#page=7)
  and [MMF99M2, A2](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Forms/MMF99M2.pdf)
  support the two-hour test with form code 17. MMF06 schedules the
  four-hour test at month 24. MMF99M4 also offers month 12 as code 18.
  Review any such record against its form version and visit history.
  Neither code can be assumed to equal laboratory `VISITNO`.
- **Actual occurrence.** Compare `M06VISIT`, `M06VISITSP`, `M06VSTDT`,
  `M06MMTT2` and `M06MMTT4` with the transmittal's visit, date and
  completion status. MMF06 item N19 concerns immune testing and stored
  samples. Its different-date flag cannot resolve an MMTT date mismatch.
  [Protocol §5.2.6](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/RTI_01TN02ProtocolVersion2.1%2011Feb08.pdf#page=31)
  allows additional tests for confirmation and masking. Preserve each
  occurrence. A repeat with fewer missing samples cannot displace the
  designated visit solely on completeness.

[Protocol §3.6](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/RTI_01TN02ProtocolVersion2.1%2011Feb08.pdf#page=17)
describes an identifier at screening and another at randomization.
Verify that the released `MaskID` spans both phases. Separately reconcile
`M03RNDNM` with `RandomizationNumber`, the allocation error and actual
dispensing. Keep the [cohort checks](ot067-068-mmtt-data-decision.md#tn02-linkage-and-timing)
for adult age and double placebo. The 1,080 allocation records cannot
serve as a screening denominator.

[MMF03, B2–5](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Forms/MMF03%201.2%2001Oct05.pdf)
can be completed for an ineligible person. The October 2005 form asks
about ages 12–35 while protocol version 2.1 §3.3 specifies 8–45. Check
the applicable version and age at the test. The age flag
`M03AGE1235` cannot isolate adults. Likewise, `M03STCPEP` records a
threshold check and `M03DONE` covers the four-hour test together with
other screening and baseline procedures. Neither supplies draw-level
results. If date intervals are preserved, check the protocol's timing
of the qualifying test at least 21 days after diagnosis and at most
37 days before randomization. That window alone cannot identify a test.

## From the clock to the laboratory value

Both March 2007 specimen forms, version 2.0, record the calculated BOOST
volume, MMTT start, completion and sample count in B3–6. In B7–13 each
nominal slot (−10, 0, 15, 30, 60, 90, 120 minutes) has one 24-hour
draw clock to the minute, separate glucose and C-peptide collection
flags and a comment. MMF99M4 continues through minute 240. Neither
form includes 45, 75 or 105 minutes. The planned month 12 test also
lacks minute 150. The [synthetic replication](ot068-replication-results.md)
therefore supplies no basis to assume denser paired measurements here.

| Question | Public evidence | What remains to verify |
| --- | --- | --- |
| When was the test? | For prefix `MM4` or `MM2`, `VISIT` and `SPECDT` give the visit and specimen date. The SAS date format is `IS8601DA.`. The [RTF dictionary](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/Protocol_2.Data%20Dictionary.rtf) instead lists `Age_At_Specimen_Collection` in days. | Confirm the delivered representation, date masking and comparability with the lab's character field `SAMCOLDT`. |
| What was the elapsed time? | `MM4START` and `MM2START` are distinct from draw fields such as `MM4TIMEM10`, `MM4TIME0` and `MM2TIME120`. The SAS time format is `IS8601TM.` with informat `TIME.`. | Establish whether start means first sip and whether observed times and intervals survive export. The forms refer to instructions on the reverse. The public copies provide no first-sip definition. |
| Was blood collected? | Fields such as `MM2GLUC120` and `MM2CPEP120` are one-character flags. `MM2CMPLT` concerns test completion. | Check missing codes, deviations and whether both tubes share the recorded time. A collected tube need not yield a reportable value. |
| Which result belongs here? | The [lab dictionary, p. 49](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20Documentation/TN02_Data%20Dictionary.pdf#page=49) lists `SAMPLENAME`, `RESULTNAME`, `RESDESC`, `STFCRASHNO` and `PCDTIME`. | Obtain the code definitions and the mapping to a draw, analyte and primary or quality-control sample. No meaning label establishes that `PCDTIME` is a draw time. |
| Which value is usable? | `RESULT` is character, `RESULTVALUE` numeric. `RESCOMM` and `REFRANGE` provide other candidate context. | Establish precedence, raw units, assay and quantification limits by visit, substitutions, reruns and final status. Preserve censoring and discordant values. |

**Why the two IDs are insufficient on their own.** A transmittal row
has just one `Sample_MaskID` beside all seven or eleven clocks. The
forms show a main barcode and a separate split-duplicate barcode
(MMF99M2 B16–17 and MMF99M4 B20–21, PDF pp. 1 and 3). The CSV lists
no separate QC barcode field. SAS character widths for `Sample_MaskID`
are 20 on transmittals and 8 in the lab. Different widths alone neither
prove nor exclude a match. Never truncate identifiers. Even a unique
match to one form would still leave several candidate clocks for
a result without a validated sample or result code.

The [integrity report, pp. 6, 9–11 and 29–30](https://repository.niddk.nih.gov/public/study_document/TN02-V2/TN-02%20DSIC/DSIC_TrialNet%20TN-02_v1.0.pdf#page=11)
lists neither MMTT transmittal among the files used for its tabulations.
Table 2 mentions `RESULTNAME` value `PEP120` beside the two-hour
C-peptide AUC mean, yet the report explicitly leaves that AUC
uncomputed. This does not establish a minute-120 concentration, a
validated AUC field or the other time codes. The script labels visits
1 and 17 as baseline and month 12 after selecting HbA1c. Its repeated visits within participant
show why that combination needs checking. The example cannot establish
the visit codes or duplicate rate for MMTTs or justify keeping the first
result.

## How much paired evidence exists?

[Bundy et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5117187/#T3)
report 40 TN02 controls with an observed one-year transformed C-peptide
AUC mean. The [six-trial analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC11294635/)
used complete baseline and follow-up MMTTs for glucose and C-peptide
at 0, 30, 60, 90 and 120 minutes. Neither provides a count of eligible
adult TN02 pairs with both analytes linked to actual draw times at
all six scheduled slots from 0 through 120, including minute 15, in v2.
This is a coverage check. Only 0 and 120 are mandatory time points
by default in the current synthetic analysis.

[Lachin et al., Methods and Procedures](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0026471)
describe the nominal zero sample immediately before ingestion and
substitution of the assay's lower quantification limit for non-measurable
values before AUC calculation. A published AUC can therefore coexist
with a censored draw. Whether the released fields contain substitutions
is unknown. A pre-drink draw can also precede the meal clock. For example,
an invented 08:59 draw, 09:00 meal start and 11:02 final draw give
−1 and +122 minutes. Neither nominal label supplies the exact measured
endpoint required by the [current synthetic analysis](../observation-analysis.md).

## Decision and next evidence

1. **Resolve the metadata before conversion.** Seek an authoritative v2
   data specification or an approved, entirely invented worked example
   tracing both visits through the participant, test, primary or QC
   specimen, analyte, nominal slot, actual draw clock and reported
   value. Require the start-event definition and date and clock masking
   rules. TN02 is under controlled access for type 1 diabetes and
   related complications. The [NIDDK-CR FAQ](https://repository.niddk.nih.gov/faq)
   describes internal specimen linkage files as normally withheld.
   This general policy does not settle whether the supplied TN02 fields
   suffice for within-study linkage.
2. **If authorized later, measure coverage before analysis.** Start
   from the intended cohort. Count missing, repeated and conflicting
   tests, unresolved or multiple lab matches and unusable values by
   visit and slot. Check elapsed times against nominal labels, including
   offsets at 0 and 120. Keep −10 separate. Report the intersection
   passing both visits, full glucose and C-peptide coverage and all
   cohort checks under the [applicable disclosure rules](ot067-068-mmtt-data-decision.md#controlled-access).
   Do not round, impute or move endpoints to manufacture eligibility.
3. **Stop if the meal anchor or result mapping cannot be established.**
   Assess the [imatinib alternative](ot067-068-mmtt-data-decision.md#which-source-to-check-next)
   against the same criteria. A nominal-time concentration analysis
   would require a separately defined question.

This review used public documentation and aggregate metadata only.
No participant records, access application, external inquiry or
converter were involved.
