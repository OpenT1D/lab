# TN05 v2 CSV field mapping for paired MMTTs

**Public metadata audit · 22 November 2026.** The
[OT-067/068 decision](ot067-068-mmtt-data-decision.md) selects the screening
and 12-month four-hour mixed-meal tolerance tests (MMTTs) as the candidate route
for a paired 0–120-minute secretion analysis in adults assigned to placebo.
The trial manual identifies where actual draw times were to be recorded.
Their presence and linkage in the TN05 v2 CSV release are unconfirmed.
Participant-level joins, result units and censoring are also unconfirmed.
The converter remains deferred.

The [source comparison](ot067-068-mmtt-data-decision.md#which-source-to-check-next)
prioritizes TN02 for further investigation. Its timed transmittal tables
cannot supply missing clocks for TN05.

## Release evidence

NIDDK-CR lists TN05 Version 2, DOI `10.58020/1bv7-0y43`, under controlled
access. We inspected the production catalogue's CSV column metadata for all
31 listed tables and the inventory of 35 public documents. Research Labs has
the same 12 columns in the same order as the public SAS dictionary, p. 67.
The dictionary documents SAS types and display formats. CSV filenames,
encoding, delimiters, date rendering, raw tokens and row grain still need
release-specific evidence. The audit used public documentation and metadata.
[Production catalogue](https://repository.niddk.nih.gov/study/76),
[DataCite release metadata](https://api.datacite.org/dois/10.58020/1bv7-0y43),
[TN05 data dictionary](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Data%20Dictionary.pdf)

Distinguish three inventories. The [October 2012 integrity report, §3](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20DSIC/DSIC_TrialNet-05%20Rituximab_final.pdf#page=5)
mentions 27 submitted datasets. The [December 2012 archive roadmap, pp. 1–3](https://repository.niddk.nih.gov/public/study_document/TN05_V2/tn05_roadmap.pdf)
already lists 31 SAS files, with no supplied SAS file for RIT06 randomization.
The catalogue lists 31 tables for v2, updated 24 February 2021. These counts
alone establish neither identical contents nor which files changed.

| Research Labs columns in catalogue order | Documented role | Proposed use |
| --- | --- | --- |
| `event_title`, `MaskID` | Specimen collection form label and masked participant identifier | Retain both. Confirm the exact MMTT form labels and the scope of the masked participant key. |
| `SPEC_NAME`, `SampleMaskID`, `TEST_NAME` | Specimen label, character masked sample identifier and laboratory test label | Use the specimen and test labels together for challenge type, analyte and nominal minute. Preserve `SampleMaskID` as text and verify its grain and linkage. |
| `RESULT`, `OUTCOME` | Character result and outcome fields | Retain both original tokens. Parse a value, unit and status only under a documented, analyte-specific rule. |
| `Visit`, `Date_of_Draw` | Visit label and SAS calendar date (`MMDDYY10.`) | Use as visit and specimen-date evidence. Confirm visit aliases, date serialization and alignment across files. |
| `Date_at_Test_Results_Reported`, `Date_Received`, `Date_Shipped` | SAS calendar dates for lab reporting, receipt and shipment | Preserve separately from the collection date and meal-relative clock. |

## Participant, visit and specimen links

The 2007 draft Manual of Operations places four-hour tests at screening,
month 12 and month 24. Screening MMTT and the week-0 randomization visit are
distinct events. The manual lists Week 52 as Month 12 and gives different
visit windows according to the associated procedures. The participant-specific
schedule in the manual uses the randomization date for follow-up targets.
The trial article describes its one-year outcome relative to the first infusion.
Preserve both dates and verify the applicable scheduling anchor and window for
the released test. The pretreatment MMTT supplies the candidate analytic baseline.
The historical data integrity check (DSIC) selects `Screening` and `52 weeks`
among the visits it processes for `PEP120`. That selection supports the
candidate labels. Coverage of the full paired series and its linkage remain
unverified.
[Manual of Operations, §§7.2.5, 12.3 and 14.3 and Appendix G](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Manual_of_Operations.pdf),
[TN05 trial article](https://pmc.ncbi.nlm.nih.gov/articles/PMC6410357/),
[DSIC, Appendix 1, pp. 17–18](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20DSIC/DSIC_TrialNet-05%20Rituximab_final.pdf)

| Link or context | Verified public metadata | Needed to admit a pair |
| --- | --- | --- |
| Participant and assigned arm | Participant Registration and Participant Treatment Table expose `MaskID`. Treatment Table includes `TreatmentName`, `RegistrationGroup`, `Randomization_Date`, `Treatment_Start_Date` and `SequenceNumber`. The DSIC uses `TreatmentName` on rows with a randomization date and presents placebo and rituximab groups. | Confirm one masked person across the required tables and a documented rule that identifies one randomized assignment per person. Retain repeat treatment rows and exclusions until resolved. Confirm the assigned arm independently of received treatments. |
| Analytic baseline | Screening Form RIT01 exposes `MaskID`, `Visit`, `Date_of_Visit`, `Date_At_MMTT`, `Age` and `sex`. The form has a field for the four-hour collection date. The public RIT06 form records age and randomization date at week 0. Its CSV export was not identified. | Link the qualifying pretreatment test to its screening record and assignment. Establish age at the selected baseline, especially near the adult cutoff. Treat clinic, test and randomization dates as separate fields. |
| Month 12 and missing visits | RIT12 exposes `MaskID`, `Visit`, `Date_of_Visit`, `_4HourMMTT` and `Date_At_4HrMMTT`. The RIT16 dictionary gives `VistMissed` and `MissedVisitInfant` the same missed-visit label and lists `ReasonForMissedVisit`. | Verify which field and codes apply to TN05. Both paper forms use code 18 for Month 12. Confirm its relation to the lab visit label `52 weeks` and identify one qualifying test per visit. |
| Challenge and specimen | The manual specifies four-hour form `RIT99M4` and a separate `MMT4` barcode block per test. The block's labels associate the transmittal form and its timed specimen tubes. Research Labs exposes `event_title`, `SPEC_NAME`, `TEST_NAME`, `SampleMaskID`, `MaskID`, `Visit` and `Date_of_Draw`. | Verify how the form event and barcode block were carried through masking. Establish a unique test instance and a traceable link from each analyte result to its specimen and timed draw. A participant/date or label alone cannot separate repeated tests. Distinct glucose and C-peptide tubes may have distinct masked specimen identifiers. |
| Eligibility and visit context | RIT02 lists `Date_At_T1DDiag`. RIT03 and RIT12 document body size (`WeightInKgs`/`HeightInCm` and `WeightKG`/`HeightCM`). RIT09/RIT10 cover insulin or medications and RIT21 covers deviations. The lab workbook labels `CREA` as creatinine in the chemistry panel. | Link dated renal measures and units, body size and relevant medication, fasting, meal dose/completion and deviation records to each test. Validate timing relative to the challenge before use. |

The historical DSIC script annotates the treatment filter for a nonmissing
randomization date with 115 records (40 placebo). After many-to-many joins
on `MaskID` and duplicate removal it notes 87. Table 1 reports 87 randomized
participants (30 placebo). These annotations illustrate why a filter alone
cannot identify the randomized roster. Check cardinality at each link and
retain orphaned, repeated and conflicting records for review. The DSIC
supplies no count of eligible complete adult placebo pairs.
[TN05 dictionary, especially pp. 31, 34, 37–41, 44, 66–70 and 74](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Data%20Dictionary.pdf),
[RIT01 screening form](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Forms/RIT01%20-%20Screening031506.pdf),
[RIT06 randomization form](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Forms/RIT06%20-%20Rand031506.pdf),
[RIT12 follow-up form](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Forms/RIT12%20-%20FollowUp090506NEW.pdf),
[DSIC, pp. 7 and 13](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20DSIC/DSIC_TrialNet-05%20Rituximab_final.pdf#page=13)

### Resolving the two collection dates

The 26 December 2026 recheck found a conditional date on each blank form.
After aligning `MaskID` and visit, compare Research Labs `Date_of_Draw`
with the collection date supported by the form. First confirm how the
export represents checkboxes, conditional blanks and unknown values.

| Form | Collection date to check |
| --- | --- |
| [RIT01, pp. 1–2](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Forms/RIT01%20-%20Screening031506.pdf) | If `_4HourMMTTCollectedOnVisitDate` is affirmative, reconcile `Date_of_Visit` and the screening completion date `Date_At_ScrnVisitComp` with the draw date. A negative response directs staff to supply `Date_At_MMTT`. It can indicate a test on another day. |
| [RIT12, metabolic testing](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Forms/RIT12%20-%20FollowUp090506NEW.pdf) | Check `_4HourMMTT` for collection. Staff enter `Date_At_4HrMMTT` only for a different date. For a confirmed collection with a documented same-day blank, check `Date_of_Visit`. |

A blank alone establishes neither collection nor absence. RIT12 distinguishes
pending (`?`) from permanently unavailable (`*`) information on paper.
Verify their export handling separately from lab censoring. Retain conflicting
dates and multiple matches for adjudication against test and specimen keys.

Use the following checks before accepting a candidate link.

- **Screening.** Reconcile RIT01 `Date_At_Diagnosis` with RIT02
  `Date_At_T1DDiag`. The [30 August 2009 protocol, §§3.2.1 and 5.6](https://repository.niddk.nih.gov/media/studies/tn05-anticd20/tn05_protocol.pdf)
  places the MMTT at least 21 days after diagnosis and within 37 days of
  randomization. Check initial treatment separately against 100 days from
  diagnosis and 37 days from the test. The [draft manual, §§7.2.5–7.3](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Manual_of_Operations.pdf#page=52)
  schedules the MMTT within seven days after screening, allowing a same-day
  arrangement for travel constraints. Randomized participants received an
  additional identifier. Verify how screening and randomization identifiers
  map to `MaskID` across visits. Flag deviations for review against the
  applicable protocol version. The trial's Table 1 reports up to 109 days
  from diagnosis to first infusion in the placebo group.
  [RIT05, item B6](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Forms/RIT05%20-%20Eligibility050107.pdf)
  (`PatientStimulatedCPeptidelevel`)
  can corroborate eligibility (stimulated peak ≥0.2 pmol/mL in the
  [trial article](https://pmc.ncbi.nlm.nih.gov/articles/PMC6410357/)).
  It supplies neither the timed concentrations nor a quantification limit.
- **Week 52.** The [draft manual, §12.3, pp. 12-4–12-5](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Manual_of_Operations.pdf#page=92)
  gives visit windows of ±2 days with the phiX174 course and ±14 days
  otherwise. RIT01 `ParticipantAgreedToReceivePhiX` records consent.
  The [March 2006 RIT16 form](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Forms/RIT16%20-%20MissedVisit031506.pdf)
  instead mentions five days around the target after month three. Resolve
  the applicable version, participation (including RIT19), assigned schedule
  and whether the window applies to a separately dated collection before
  classifying a deviation.
- **Late or missing.** RIT16 covers visits never rescheduled and excludes
  inactive participants. Its absence cannot establish completion.
  [Manual §12.4](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Manual_of_Operations.pdf#page=94)
  allows a late visit before the next scheduled visit. A delayed month 9
  visit could be close to month 12. Never assign by nearest date alone.
- **Quality control.** Protocol §3.7 allows duplicate collections in a subset
  aged ≥18 and weighing ≥50 kg. The [manual's split duplicate program](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Manual_of_Operations.pdf#page=206)
  describes separate participant-like QC identifiers. Check whether such
  records were excluded or flagged before masking. The public documents
  do not establish that any timed TN05 result is a QC duplicate.

Retain each source result with its source row reference, participant, ordered
visit, challenge instance, specimen/result identity, analyte, nominal slot,
actual minutes, value, unit and status. Form a paired-analyte observation only
after both tubes are linked to the same timed draw. Preserve analyte-specific
clocks where supplied and resolve discordances under an explicit timing rule.
Keep the intended visits and expected sampling slots in coverage even when
one or both analytes are absent. A single linked result retains its value and
clock. Record absent results, unsuccessful linkage and censoring separately,
with unknown draw times left unset.

## Nominal schedule and measured time

The shared TN01/TN02/TN05 lab workbook pairs four-hour MMTT specimen labels for
glucose and C-peptide with `GLU<n>` and `PEP<n>`, where `<n>` is one of
−10, 0, 15, 30, 60, 90, 120, 150, 180, 210 or 240. For example, `PEP120`
also occurs for two-hour MMTT and OGTT specimens, and plain `GLU` occurs in
chemistries. Require a consistent four-hour specimen label and analyte code
and an independently resolved test instance. Keep the −10 sample as fasting
context and observations after 120 outside the selected analysis window.
[Lab label workbook](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TrialNet%20Lab%20Value%20Labels-TN01_TN02_TN05%2020120202.xlsx)

The [TN05 registry results](https://clinicaltrials.gov/study/NCT00279305?tab=results)
and [registry record](https://clinicaltrials.gov/api/v2/studies/NCT00279305)
describe the one-year primary outcome as a weighted mean of six C-peptide
measurements at 0, 15, 30, 60, 90 and 120 minutes. This excludes the −10
draw from that calculation. The description uses nmol/L and the outcome
table uses the equivalent pmol/mL. Neither establishes the unit of a raw
CSV token. The individual data sharing statement points back to NIDDK-CR.
The registry provides no additional link to actual draw times.

The [alternate dictionary](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/Protocol_5.Data%20Dictionary.rtf)
also identifies the specimen form, sample ID and draw date without a
meal-start or draw clock in the lab result block. The [2009 collection schedule](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/RTI_8aAnti-CD20ProtocolSynopsisSpecimenCollectionSchedule.pdf#page=2)
lists plasma for the four-hour MMTT. This supports the collection manual's
matrix description but leaves the conflicting serum wording below unresolved.

Appendix G of the manual calls the draw just before drinking the nominal
zero sample, starts the study clock at the beginning of the drink and directs
staff to record each draw's actual start time on the transmittal form. Form
comments were intended to capture missed draws and procedural deviations.
The catalogue has no standalone RIT99M4 document or named RIT99M4 dataset.
The Research Labs, RIT01 and RIT12 schemas expose dates for
collections or visits. Exclude RIT08 `_15MinTime` and `_2HoursTime` from
the meal timeline. They record vital signs during infusion monitoring.
The public metadata reviewed supplies no field or
crosswalk for actual draw times, a recorded meal-start anchor or a documented
elapsed-time value in the CSV. A form requirement is evidence of intended
collection. Filled form values, field precision and release coverage remain
unknown.
[Manual of Operations, Appendix G, printed pp. 19–23](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Manual_of_Operations.pdf#page=227),
[production catalogue](https://repository.niddk.nih.gov/study/76)

The [manual, Appendix G, pp. 17–20](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Manual_of_Operations.pdf#page=224)
specifies a 10–16 hour fast and Boost at 6 mL/kg (maximum 360 mL), consumed
within five minutes. Check delivered dose and completion at both visits.
Even an exact clock for the pre-drink draw and another for the last draw
only give a draw-to-draw interval if the first sip time is unknown. A draw
120 minutes after that first sample could be early relative to the meal.

To derive actual minutes, obtain either documented elapsed times with their
anchor or link the recorded meal-start and draw clocks for the same test.
Preserve clock precision, nominal slot, actual time and deviations
independently for each result. An analyst must justify any boundary rule for
the empirical study, including the pre-drink draw. A future synthetic
rehearsal through the current importer requires measured 0 and 120 minutes.
A specimen label or date cannot supply elapsed minutes or justify rounding or
extrapolating a missing endpoint.
[Current observation contract](../observation-analysis.md#local-observation-contract)

## Units, assay and censoring

| Item | Verified public evidence | Release-level decision pending |
| --- | --- | --- |
| C-peptide unit | The trial reports the 0–120-minute time-averaged C-peptide concentration (AUC divided by duration) in pmol/mL. The dictionary defines `RESULT` as text and the lab workbook has no unit column. | Confirm the raw `PEP` result unit by assay and era. With a documented molar unit, 1 pmol/mL equals 1 nmol/L and 1,000 pmol/L. The synthetic CSV contract uses nmol/L and the estimator uses pmol/L. |
| Glucose unit | The manual uses mg/dL for the home-meter screening criterion. The label workbook identifies timed `GLU` samples by analyte and nominal slot. | Establish the laboratory `GLU` unit separately from meter values and diabetes management summaries. Map to mmol/L only after confirming the unit and a versioned conversion. |
| Specimen and assay | The manual's collection section specifies plasma for both analytes, with EDTA for C-peptide. Appendix G's preparation text says serum, and the primary article describes serum C-peptide. | Reconcile matrix wording against lab method documentation linked to the delivered records. Establish platform, batch or era, calibration, limits and precision. |
| Non-measurable C-peptide | The DSIC converts selected `RESULT` strings to numbers. Published analyses including TN05 controls used different rules for low values. | Obtain the permitted raw `RESULT`/`OUTCOME` value vocabulary, the applicable detection and quantification limits, and evidence of whether substitutions were already applied in the CSV. The trial's eligibility threshold is a separate quantity. |

[Lachin et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3213096/) describe
central C-peptide measurement in Seattle and replacement of non-measurable
timed values with the limit of quantification (LOQ) before AUC calculation.
[Greenbaum et al., Research Design and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3402330/)
assigned half the lower limit of detection to values below that limit.
[Wentworth et al., Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6518395/)
also used half the detection limit for undetectable values. Their April 2014
TrialNet extract included TN05. They report plasma C-peptide measurement
with a TOSOH 2000 and sensitivity of 0.017 nmol/L for TrialNet. Do not assign
that sensitivity as a row-specific detection limit or LOQ. None of these
analyses establishes the encoding of v2 results.

Keep observed numbers, below-limit results with their applicable bound, samples
missed or unsuitable, blanks of unknown meaning and source-substituted values
distinct. A number matching a limit can be a measured value or a substitution.
Evidence for the source encoding is required to classify it. Carry the
original token, status reason, original unit and conversion identity. Reject
unknown scales and ambiguous censoring from estimation and retain them in
coverage. The published AUC and DSIC tabulation are separate from the row-level
encoding and the modeled secretion endpoint.
[TN05 trial article, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6410357/),
[Manual of Operations, §21 and Appendix G](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20Documentation/TN05_Manual_of_Operations.pdf),
[DSIC, pp. 7 and 17–18](https://repository.niddk.nih.gov/public/study_document/TN05_V2/TN-05%20DSIC/DSIC_TrialNet-05%20Rituximab_final.pdf)

## Evidence needed before implementation

The [synthetic importer](../observation-analysis.md#local-observation-contract)
requires an empty numeric cell for `missing` or `below_loq`. Only C-peptide
supports `below_loq`. Missing or censored C-peptide prevents estimation.
Missing glucose can leave a calculated total but prevents a resolved paired
direction. Preserve any richer source statuses separately and flag cases
that the rehearsal cannot represent.

1. An authoritative, versioned CSV schema or permitted metadata-only example
   with the physical file format and participant, visit, assignment,
   challenge, specimen and result keys. Include the RIT99M4 or equivalent
   clock fields and their link, precision and meal-start semantics.
2. A release-specific lab mapping for `PEP` and `GLU` values and units, matrix
   and assay, and the complete status and limit vocabulary, including any
   numeric substitution, missing sample and replicate rules.
3. Once that metadata supports the mapping, a publishable invented example
   with independently expected rows and outcomes for one clean pair.
   Preserve unresolved and rejected rows and test duplicate, mismatched
   challenge, missing endpoint, censoring, wrong-scale and reordered-export
   cases. Usable-pair counts require an authorized audit in an approved
   environment.

The timing fields are the first unresolved dependency. If the format supplies
only nominal labels, the selected actual-time route stays ineligible. Project
access, scientific review and independent user acceptance retain the separate
gates in the [paired-study decision](ot067-068-mmtt-data-decision.md#reuse-and-next-step).
