# QC and preprocessing rules (Phase 3)

Status: FINAL except two lines marked **OPEN** (field-map check, pipeline version after the pilot).
These rules are fixed before any QC result is seen. The commit date is the proof.
Any later change goes in the "Deviations" section at the end, with date and reason.

Date fixed: **2026-12-16**

## 1. Data and metadata facts (from `results/sidecar_check.txt`)

| Item | NEUROCON | Tao Wu |
|---|---|---|
| Resting-state scans | 85 (two runs per subject, one control has one) | 40 |
| TR (rest) | 3.48 s | 2 s |
| Volumes | 137 | 239 |
| Slice timing in sidecars | absent | absent |
| Phase-encoding direction in sidecars | absent | absent |
| Field maps | **OPEN: check the raw folders for field-map files and write the result here** | same |

Decisions that follow from the metadata:

- Slice-timing correction is not applied, because slice timing is not in the sidecars. Documented as a limitation.
- Susceptibility distortion correction is not applied, because phase-encoding direction and field maps are not available. Documented as a limitation.
- The same pipeline, version and options are used for both sites and all subjects.

Pipeline and version: **OPEN: filled after the pilot (3C), for example fMRIPrep x.y.z in Docker**
Exact command and date: recorded in the thesis log.

## 2. Motion measure

- Measure: framewise displacement (FD, in mm) from the pipeline's confounds table.
- Per scan, report: mean FD, and the share of volumes with FD above the scrubbing limit.

## 3. Limits (each is applied to a scan and is not changed afterwards)

| Rule | Value |
|---|---|
| Scrubbing limit per volume (volume flagged if FD above) | **0.5 mm** |
| Mean FD limit per scan (scan excluded if above) | **0.3 mm** |
| Minimum data kept after scrubbing | **240 s (4 min)** |

Minimum in volumes (derived, for checking):
- NEUROCON (TR 3.48 s): 240 s is 69 volumes (of 137).
- Tao Wu (TR 2 s): 240 s is 120 volumes (of 239).

A scan is excluded if mean FD is above the limit, or if fewer volumes than the minimum remain after scrubbing.

Reason for the values: with only 83 subjects, strict limits would remove too many participants, and patients tend to move more than controls. The limits lie inside the range commonly used in the literature (about 0.2 to 0.5 mm).

## 4. Visual checks

Looked at in the pipeline's HTML report for each scan. One verdict per scan: pass, fail, or doubtful. A doubtful scan is decided once, with the reason written down, before the group comparison is run.

- Brain extraction: no large parts of brain removed or skull left in.
- Registration to the template: functional image aligned with the anatomical image and the template.
- Coverage: whole brain present, no regions cut off at the field-of-view edges.

Note: the Tao Wu subject IDs contain the group label, so the checks cannot be fully blind. Review the reports with the group column hidden where possible and say so in the thesis.

## 5. NEUROCON with two runs

- Each run is preprocessed and checked on its own.
- A run that fails a rule above is excluded; the subject stays if at least one run passes.
- Features (Phase 4) are the average over the runs that pass.
- A subject with no passing run is excluded.

## 6. Cleaning strategy (applied in the Phase 4 extraction with Nilearn)

Main strategy (fixed):
- Motion: 6 parameters, their derivatives, and squares (24 parameters).
- White matter and CSF signals.
- Scrubbing of volumes above the limit in section 3.
- Global signal regression: **not applied in the main strategy**.
- Band-pass filter: 0.01 to 0.1 Hz (below the Nyquist limit of both sites: 0.144 Hz at TR 3.48 s, 0.25 Hz at TR 2 s). The TR of each scan is passed explicitly.

Sensitivity variant (fixed): the same strategy with global signal regression.

## 7. Subject-level exclusion

A subject is excluded if no scan of that subject passes sections 3 and 4. The following are reported per site and group: number of scans and subjects excluded, reasons, the new class balance, and the new majority-class rate.

## 8. Motion as a confound (reported, not an exclusion rule)

- Mean FD compared between PD and HC within each site (Mann-Whitney U), and its relation to age.
- If patients move more, this is reported and its effect is checked in Phase 4.

## 9. Deviations

None so far. Every later change is listed here with date and reason.
