# Task 3: cross-paper synthesis

Built from `papers.csv` (17 rows: 15 primary studies, 2 reviews) and `dzialas_rsfmri_filtered.csv` (21 rows from Dzialas Tables 3-4). Page numbers are those in the matrix.

## Read this first: what the evidence can and cannot support

- The 15 primary rows are the papers you were sent or chose, not a random sample of the field. Say "in the studies reviewed here", not "in the field".
- The 21 Dzialas rows come from the review's tables. Their numbers are as Dzialas reports them and were not checked against the original papers.
- Five studies sit in both files (Rubbert, Shi 2022, Cao, Xu, Long), and three Dzialas rows (Shi 2021, Shi 2022 x2) share the same 59/41 Dataset 1. Counts below are deduplicated where it matters.
- "Unclear" in a leakage flag usually means "not reported". That is a finding about reporting, but it is not the same as "leakage present".

---

## F1. Reported accuracy tends to fall as sample size grows, but the trend is weak

**Evidence (Dzialas PD vs HC rows, n = 15 with a usable subject count, median n about 100):**

| Subjects | Studies | Mean reported accuracy | Range |
|---|---|---|---|
| under 75 | 5 (Zhang, Ding, Jin, Gore, Long) | 87.6% | 80-97% |
| 75-124 | 7 | 84.0% | 76-96% |
| 125 or more | 3 (Park, Tian, Shi 2022) | 77.7% | 75-80% |

Spearman rho = -0.47, p about 0.08, so not significant at n = 15. Excluded: Qu (accuracy unclear) and Chan (n counts samples, not subjects).

**Caveat:** The three largest studies are also the ones with the least headroom for leakage. The pattern shows that small studies are optimistic. It does not show that accuracy is a function of n.

**Survey use:** Related Work, "sample size and optimism". Cite Dzialas for the field-wide picture and this table for the rs-fMRI subset.

## F2. Nominal sample size overstates the number of independent subjects

**Evidence:**
- Solana-Lavalle: 217 images from 68 PD patients, with 226 control images (solanalavalle2024causalforest, p. 3).
- Patil: 447 scans implied for 164 PD / 234 controls, with follow-up visits treated as independent subjects (patil2024scannerbias, p. 8).
- Chan (Dzialas Table 3): n = 376 samples from an unclear number of subjects, accuracy 100%.
- Donisi: 17 HC upsampled to 112 with SMOTE before CV (donisi2025connectomes, pp. 6-8).
- PPMI offers few healthy controls: 5 of the 6 PPMI-based PD-vs-HC studies use 18-24 HC (badea 18, qin 24, xu 22, solana 22, patil 19; li has 44).

**Survey use:** Methods-comparison table needs a "unit of n" column (subjects vs scans). Discussion: n alone is not comparable across papers.

## F3. Reported accuracy tracks validation design more than sample size or model

**Evidence (15 primary studies; tasks differ, so this is a pattern, not a ranking):**
- The five highest headline numbers are neehal 100%, solana 97.6%, donisi 96.7%, xu 96.4% and li 91.6%. All five have no independent test set, and each has at least one "yes" or "unclear" on the leakage items (neehal: same subject in train and test, p. 3-4).
- The three studies with "no" on all three leakage items report much lower numbers: badea about 50% cross-dataset, guo 71.6%, rubbert 76.2% nested CV.
- Other nested-CV results: shi2022radiomics 78.1% (nested 10-fold x20); germani R2 of 0.049 / -0.164 under the original nested scheme against 0.304 / 0.242 published (p. 23, p. 19).
- Cao 2020: 100% in training, 85% in the test set (snowballing log S27, not yet in the matrix).
- Dzialas: leakage studies 87.5% vs 84.6% accuracy, not significant after correction (p. 8).

**Caveat:** guo (within-PD staging) and badea (cross-dataset transfer) are different tasks from PD vs HC.

**Survey use:** This is the central argument for the Discussion: headline accuracy is not comparable across papers.

## F4. Leakage risk and missing external tests are the norm, not the exception

**Evidence (15 primary rows, leakage flags):**

| Flag | yes | unclear | no |
|---|---|---|---|
| Feature selection before split | 1 (szewczyk) | 8 | 6 |
| Same participant in train and test | 1 (neehal) | 4 | 10 |
| Tuning on test data | 1 (germani) | 8 | 6 |

- 12 of 15 have at least one "yes" or "unclear" on these three items. Only 3 (badea, guo, rubbert) are clean on all three.
- Independent test set: 4 yes, 11 no. Only badea and qin are tests on a different dataset with both classes. Boutet's is the same institution and szewczyk's validation has 13 PD and no controls.
- Dzialas rs-fMRI subset: 3 of 21 pass all five quality criteria, 1 of 21 has an external test set. Dzialas overall: 20% pass all five, 7% of aims have an external test set, about 5% lower accuracy (p. 8).

**Caveat:** The 9 studies with an "unclear" flag mostly lack reporting detail, not proof of leakage.

**Survey use:** Evaluation-rigor section. Use the five Dzialas criteria as the reporting checklist.

## F5. Where external tests exist, they point in different directions, and one pair is worth checking

**Evidence:**
- Badea: cross-dataset mean accuracy 0.497 (range 0.225-0.70) against 0.51-0.66 for same-dataset random splits; NEUROCON vs Tao Wu R = -0.146 (pp. 11, 15-16).
- Qin: external validation on FCP/INDI gives 89.1% accuracy, AUC 0.931, specificity 75.8% (p. 4).
- Qin's external set comprises NEUROCON (27/16) and Tao Wu (20/19), the same two datasets on which Badea found no transfer. The features and harmonization differ (STN seed connectivity with SMA harmonization fitted on pooled sites, p. 3, against all-ROI-pair FC in Badea).

**Caveat:** This is a hypothesis, not a contradiction. The two papers do not test the same thing, and Qin's Results and Discussion numbers conflict (pp. 4-5).

**Survey use:** Discussion, "does anything generalize across sites?" Verify the dataset overlap in Qin Table 1 before writing it.

## F5b. Data source and scanner act as shortcuts

**Evidence:**
- Patil: baseline CNN reaches 94.7% at the subject level while classifying the scanner protocol with 100% accuracy; de-biased models drop to 65-83% (pp. 17-18). All PD come from PPMI and 215 of 234 controls from NIFD (pp. 8, 11).
- Solana-Lavalle: PD from PPMI, most controls from FCP across 33 sites, controls younger, TR differs (p. 14).
- 10 of 15 primary studies use PPMI data. Only Qin harmonizes across sites. Shi 2022 pools three scanners with no harmonization.

**Survey use:** Related Work on dataset shift. Pair with Dzialas on PPMI circularity (15 of 17 SPECT studies used PPMI, p. 8).

## F6. Classical models dominate, and head-to-head comparisons are few and untuned

**Evidence:**
- Primary studies: 11 of 15 use classical models as the main classifier (SVM, LR, LDA, boosted or tree ensembles, threshold). 4 use deep models: guo (LSTM), patil (CNN variants), li (3D ResNet) and xu (DNN on a UMAP embedding).
- Dzialas subset: SVM is the best model in 16 of 21 rows, DNN 1, graph CNN 1, RF 1, LR 1, boosted logistic 1.
- Deep-model results span 59-67% balanced accuracy (patil), 71.6% vs 66.7% majority class (guo, within PD), 91.6% (li, 10 random re-splits of one cohort, test set about 70% PD) and 96.4% (xu, dataset behind it not stated).
- Same-evaluation comparisons: donisi (defaults) ETC 96.7 vs SVM 75.3 vs MLP 62.3; guo LSTM 0.716 vs RF 0.586.

**Caveat:** Where deep models score highest (li, xu), the validation is weakest. Family and rigor are confounded, so the matrix cannot say that one family is better.

**Survey use:** Related Work organized by feature type and model family, with the claim that no family is shown superior.

## F7. Early-stage work exists, but it detects early diagnosed PD, not future PD

**Evidence (matrix):**
- Donisi: drug-naive PD vs HC, 112 / 17, internal repeated CV only, 96.7% accuracy.
- Neehal: 8 early-stage PPMI subjects, no controls, same subject in train and test; do not cite the 100%.
- Guo: Hoehn & Yahr 1 vs 2 within PD, 71.6% accuracy against a 66.7% majority rate.
- Nguyen (original study, preprint read): MDS-UPDRS at baseline and Years 1, 2 and 4 from ReHo/fALFF plus clinical covariates, R2 up to 0.56 at Year 1, with the baseline score as an input (pp. 4, 6).
- Germani (replication): severity at Years 1-4, which is largely clinical autocorrelation (p. 20).
- Long 2012 (Dzialas row): 19 early PD vs 27 HC, 87% LOOCV, with structural features added.
- None of the 17 rows predicts conversion prospectively. None uses a prodromal cohort (iRBD or at-risk). The 21 Dzialas rows come only from Tables 3-4 (PD vs HC, PD vs APS), so they say nothing about other outcome tables.

**Candidates from the snowballing log (not yet read, not in the matrix):** Rolinski 2016, Basaia et al. 2026 (n = 771, balanced accuracy 71.0% HC vs PD, over 80% HC vs iRBD, subject-wise k-fold CV), Dehsarvi 2018 thesis (75.2% prodromal vs HC).

**Survey use:** Gap statement for the thesis: early prediction with rigorous validation is essentially untested in this literature. Read the three candidates before relying on this finding, because they are the only ones that would qualify as prodromal work.

---

## Open items to verify before this goes into the survey

1. Check the Qin and Badea dataset overlap (F5).
2. Check Cwiek 2022 (lockbox performance about 13% lower, used in 16% of studies) once its note exists; it would support F3 and F4 from outside this matrix.
3. Confirm the Dzialas numbers in F1 against the original papers for at least Cao, Shi 2022, Tian and Park, which carry the large-n group.
4. If the partner's rows change the counts, re-run the leakage tally in F4.
