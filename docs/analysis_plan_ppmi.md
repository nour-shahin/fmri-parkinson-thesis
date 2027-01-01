# Analysis plan: predicting a later Parkinson's diagnosis from resting-state fMRI in the PPMI prodromal cohort

Status: DRAFT. Confirm the lines marked **CONFIRM** (with the supervisor where possible), then commit BEFORE any PPMI image
is processed. Later changes go in the last section with date and reason.

Date: **CONFIRM (YYYY-MM-DD)**

## 1. Question

Can resting-state functional connectivity measured at a baseline scan in prodromal PPMI participants (hyposmia, REM sleep
behaviour disorder, genetic carriers) predict a later diagnosis of idiopathic Parkinson's disease, better than a model using
only age, sex and cohort subgroup?

Secondary, only if time and computing allow: early untreated PD versus healthy controls (classification).

## 2. Participants

- Cohort: PPMI prodromal participants (enrollment cohort "Prodromal") with a resting-state image in IDA.
- Index scan: the first resting-state scan of each participant. Participants already diagnosed with PD at or before that
  scan are excluded.
- Counts available before processing (upper bounds): 993 prodromal participants with a matched first scan, 43 already
  diagnosed, **71 diagnosed after the scan** (median 2 years, quartiles 1 to 3), 875 without a recorded diagnosis, of whom
  534 were followed at least 2 years and 150 at least 4 years.

## 3. Label

- Positive: primary diagnosis "Idiopathic PD" recorded at a visit after the index scan, within **3 years** of the scan (CONFIRM: 3 years).
- Negative: no PD diagnosis recorded and a follow-up of at least 3 years after the scan.
- Excluded: participants with no diagnosis and a shorter follow-up (label unknown); participants who convert to another
  diagnosis (for example dementia with Lewy bodies or multiple system atrophy), reported separately.

## 4. Sample for processing

- All positives with a usable scan (about 50 to 70 expected).
- Negatives matched on age (within 3 years), sex and cohort subgroup, about 2 per positive, chosen with a fixed random seed.
- Expected total about 150 to 210 participants (CONFIRM after the supervisor's answer on computing).
- One run per participant (see the QC amendment).

## 5. Processing and QC

- Conversion with dcm2niix to BIDS; fMRIPrep 25.2.5, same options as the NITRC pilot, with slice timing and distortion
  correction only if the metadata allow it.
- QC rules: `docs/qc_rules.md` as amended by `docs/qc_rules_amendment_ppmi.md`.
- Cleaning, atlas and connectivity as in the earlier plan (Schaefer 100 regions, Pearson correlation with Fisher z).

## 6. Evaluation

- Participant-level, stratified, repeated cross-validation, with feature selection and scaling inside each fold, nested
  tuning, and balanced accuracy, sensitivity, specificity and ROC-AUC with their spread.
- Baselines: majority class, and a model using age, sex, subgroup and scanner/site only. The fMRI model has to beat the
  clinical baseline to count as useful.
- Permutation test for chance level. Site and motion are checked as confounds.

## 7. Limits stated in advance

- With about 50 to 70 positive cases and thousands of connectivity features the study is a pilot; wide confidence
  intervals are expected and no clinical use is claimed.
- Labels use the primary research diagnosis only. Conversions to other synucleinopathies are not counted as events, and
  participants without a diagnosis may convert after the end of follow-up (censoring).
- The prodromal group is heterogeneous (hyposmia, RBD, genetic) and was enrolled at many sites with different scanners
  and protocols; site effects cannot be fully removed.
- Only one external check is available at best (a different site or time period inside PPMI), not an independent cohort.
- Medication does not apply to the prodromal group, but other drugs and age-related changes may affect the signal.
- Results depend on the PPMI release used and on the availability of the images; PPMI data cannot be shared.

## 8. Deviations after this date

None so far.
