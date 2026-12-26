# Amendment to the QC rules for the PPMI data

Status: DRAFT. Confirm or edit the lines marked **CONFIRM**, then commit before any PPMI image is processed.
This file amends `docs/qc_rules.md` (committed 2026-12-16). Everything not mentioned here stays as written there.

Date of this amendment: **CONFIRM (YYYY-MM-DD)**

## Why the rules are amended

- The main dataset changed from the NITRC sets (NEUROCON, Tao Wu) to PPMI. PPMI has many scanners and sites.
- Before any of the author's own PPMI preprocessing, the summary table of PPMI's published resting-state report
  (384 scans, 194 participants, 2012 to 2019) was inspected. In that report about half of the scans have a mean
  framewise displacement above 0.3 mm (PD: 126 of 242 scans; healthy controls: 14 of 24). At 0.5 mm, 211 of 242 PD scans
  and 17 of 24 control scans pass.
- This means the amendment was made AFTER seeing the report's motion distribution, and BEFORE any QC result of the
  author's own PPMI processing exists. This is stated openly in the thesis.

## Changed rules

| Rule | Was | Now |
|---|---|---|
| Mean FD limit per scan (scan excluded if above) | 0.3 mm | **0.5 mm** (CONFIRM) |
| Sensitivity analysis | none | repeat the main analysis with a stricter limit of 0.3 mm and report both |
| Scrubbing limit per volume | 0.5 mm | unchanged |
| Minimum data kept after scrubbing | 240 s | unchanged (CONFIRM after the PPMI TR is known) |

## Added rules

1. **Several runs in one session** (for example the RL and LR series): each run is checked on its own; the participant is
   kept if at least one run passes; features are averaged over the runs that pass (same as for NEUROCON).
2. **One visit per participant for the main analysis**: the baseline visit, or the first visit with a usable scan if there is
   no baseline scan. Later visits are used only for the prediction analysis and never in the same cross-validation fold as
   the participant's other scans.
3. **Visual checks**: unchanged if the sample has at most 150 participants. If it is larger (CONFIRM): all scans with a
   mean FD between 0.3 and 0.5 mm, plus a random 25% of the remaining scans (random seed written in the thesis log).
4. **Medication state**: taken from PPMI's own annotation (de novo, OFF, ON) where available. It is reported per group and
   is never used to exclude scans after the group comparison is run.

## Deviations after this date

None so far. Every later change is listed here with date and reason.
