# nguyen2021trajectory: ReHo/fALFF plus clinical features predict current and future MDS-UPDRS in PD (PPMI, n = 82)

**Reference:** Nguyen, K. P., Raval, V., Treacher, A., Mellema, C., Yu, F., Pinho, M. C., Subramaniam, R. M., Dewey, R. B., Jr., & Montillo, A. (2021). Predicting Parkinson's disease trajectory using clinical and neuroimaging baseline measures. *Parkinsonism & Related Disorders*, 85, 44-51. https://doi.org/10.1016/j.parkreldis.2021.02.026 (full entry in `references.bib`)
**Version in repo:** the PDF is the bioRxiv preprint (this version posted 21 April 2020, doi 10.1101/2020.04.20.050971, titled "Predicting Longitudinal Disease Severity for Individuals with Parkinson's Disease using Functional MRI and Machine Learning Prognostic Models"), not the published article, and it states that it was not certified by peer review. Page numbers below refer to the preprint. The published version is reported to add external validation on PDBP and leave-one-site-out CV (from its abstract); I have not checked whether it also adds a third parcellation, so confirm against the published text before citing details.
**Type:** research article (preprint; CC BY-NC-ND 4.0)
**Read on:** 2026-11-29 | **Checked against PDF:** 2026-11-30
**PDF in repo:** yes (`literature/pdfs/nguyen2021trajectory.pdf`, CC BY-NC-ND; keep unmodified and attribute)

## Main idea

Predict the MDS-UPDRS total score at baseline (the imaging visit) and at 1, 2 and 4 years later from regional rs-fMRI regional homogeneity (ReHo) or fractional ALFF (fALFF), plus clinical and demographic covariates, in 82 PPMI patients. Four classical regressors are compared with nested cross-validation; the best models explain up to 30% (baseline), 56% (year 1) and 47% (year 2) of the variance, and feature importances are interpreted anatomically (default-mode, temporal, limbic and motor regions). The abstract states that this is the first combination of rs-fMRI and machine learning to predict future progression (pp. 1-2).

## Method

**Task and targets (pp. 3, 4):** regression of MDS-UPDRS total score (motor and non-motor; Part III taken on-medication) at baseline, year 1, year 2 and year 4; each target has its own model, and the baseline MDS-UPDRS is an input for the follow-up targets. Off-medication scores were not used because they were unavailable for over half of the subjects, and the authors argue on-medication scores better reflect underlying neuropathology. For a secondary classification, predicted and true scores are thresholded at the median of each time point (32 baseline, 35 year 1, 37 year 2, 36 year 4) into high- and low-"progression" groups (pp. 3, 6).

**Preprocessing (p. 3):** FSL MCFLIRT realignment to the mean volume; AFNI 3dAutomask; ANTs symmetric nonlinear normalization directly to an MNI EPI template; ICA-AROMA components, affine motion parameters and mean WM/CSF signals regressed out simultaneously in one step (Raval et al.). No scrubbing, motion-based exclusion or motion statistics are described, although the authors note that PD patients may move substantially.

**Imaging features (p. 4):** C-PAC; ReHo = Kendall's coefficient of concordance with the 27-voxel neighborhood; fALFF = SD of the 0.01-0.1 Hz band-passed signal divided by the SD of the unfiltered signal; Z-scored per subject. Regional means over a modified Schaefer parcellation (100 ROIs + 35 striatal and cerebellar ROIs) and BASC197. The text announces "three different brain parcellations" but names and tests two, and the search size (300 configurations, 100 per parcellation) implies three were searched.

**Covariates (p. 3):** disease duration, symptom duration, dominant symptom side, GDS, MoCA, binary tremor, rigidity, bradykinesia and postural instability at baseline; age, sex, ethnicity, race, handedness, education.

**Models and evaluation (p. 4):** ElasticNet, linear SVM, Random Forest, Gradient Boosting. Nested CV: outer leave-one-out over subjects; inner 10-fold CV with a random search of 300 hyperparameter and parcellation configurations (100 per parcellation) to choose model, hyperparameters and parcellation by RMSE; the chosen combination is refit on all training data and tested on the held-out subject. Metrics: R2 with p-value, RMSE, AUC, PPV, NPV. How the p-values were computed is not described.

**Feature importance (p. 5):** coefficients for ElasticNet and SVM, Gini importance for the tree models, median over the LOOCV iterations, normalized to 0-1; direction from univariate linear correlation; ROIs labelled using the AAL atlas.

## Data

PPMI only (public on application): 82 PD patients with rs-fMRI and an outcome score at the same visit; 53, 45 and 33 of them also have scores at year 1, 2 and 4 (p. 3). Acquisition: 3T Siemens at 8 sites, 2D EPI, TR 2400 ms, TE 25 ms, flip angle 80 degrees, 3.3 mm isotropic voxels, 68 x 66 x 33 voxels, 210 volumes, 504 s (p. 3). Table 1 (p. 4), baseline column: 67.0% male, mean age 62.1 +/- 9.8, 95.1% Caucasian, education 15.6 +/- 3.0 years, disease duration 770 +/- 565 days, baseline MDS-UPDRS 33.9 +/- 15.8, MoCA 26.7, GDS 5.4. The follow-up subsets are not the same population as the full cohort: mean baseline MDS-UPDRS is 38.0 (year 1 subset), 40.2 (year 2) and 34.9 (year 4), and the share of men is 68.5%, 82.2% and 75.8%. The year 4 subgroup has shorter disease duration (532 +/- 346 vs. 770 +/- 565 days, p = 0.03) and lower age (59.5 +/- 11.0 vs. 62.1 +/- 9.8, p = 0.22) (p. 10). No code availability statement in the preprint; code was later shared (per germani2025replication).

## Main results

**Predictive performance (Table 2, p. 6; leave-one-out):**

| Target (n) | Feature | Best model / parcellation | R2 | RMSE | AUC | PPV | NPV |
|---|---|---|---|---|---|---|---|
| Baseline (82) | ReHo | Gradient Boosting / Schaefer | 0.304 | 13.42 | 0.683 | 66.7% | 70.0% |
| Baseline (82) | fALFF | Gradient Boosting / Schaefer | 0.242 | 14.01 | 0.708 | 69.0% | 72.5% |
| Year 1 (53) | ReHo | ElasticNet / Schaefer | 0.453 | 15.86 | 0.757 | 71.4% | 80.0% |
| Year 1 (53) | fALFF | ElasticNet / Schaefer | 0.558 | 14.26 | 0.757 | 71.4% | 80.0% |
| Year 2 (45) | ReHo | ElasticNet / Schaefer | 0.471 | 13.32 | 0.717 | 65.4% | 78.9% |
| Year 2 (45) | fALFF | ElasticNet / Schaefer | 0.463 | 13.43 | 0.717 | 69.2% | 84.2% |
| Year 4 (33) | ReHo | SVM / BASC197 | 0.255 (p = 0.003) | 14.02 | 0.663 | 60.9% | 68.2% |
| Year 4 (33) | fALFF | SVM / BASC197 | 0.152 (p = 0.025) | 14.96 | 0.667 | 70.0% | 72.0% |

All other p-values are reported as < 0.0001. ReHo and fALFF perform similarly overall; models trained on both gave no significant gain (additional experiments, not shown) (p. 7). The greatest prediction errors were for outlier subjects with very high scores (p. 7). The authors compare their R2 with Hou et al. (R2 = 0.123 for Part III from ALFF) and call their models better, while noting that their target is the total score rather than Part III (p. 6), so the comparison is not like for like.

**Learned features (Sections 3.2-3.3, pp. 5-6, Fig 4):** baseline MDS-UPDRS is the strongest predictor of the year 1 score (stated for both ReHo and fALFF models), a strong predictor of higher year 2 score, and is not an important predictor of year 4 (stated in the ReHo section, p. 6).
- ReHo, lower predicted score: left orbitofrontal cortex, right posterior/middle cingulate and bilateral precuneus (baseline); right inferior frontal gyrus pars triangularis and left amygdala (year 1); right inferior temporal regions, right putamen, posterior cingulate (year 2); left orbitofrontal, right IFG triangularis, left Rolandic operculum, right middle temporal gyrus, left thalamus (year 4). Higher predicted score: disease and symptom duration (baseline), right angular gyrus (year 1), middle frontal and inferior temporal gyri (year 4).
- fALFF, lower predicted score: left superior temporal gyrus, precuneus, supramarginal gyrus, right cerebellar lobe 6, cingulate (baseline); left hippocampus (year 1); left postcentral, hippocampus, orbitofrontal (year 2); left fusiform, supramarginal, precentral, lingual (year 4). Higher predicted score: disease/symptom duration (baseline); baseline MDS-UPDRS, tremor, postural instability (year 2); right cerebellum and left middle cingulate (year 4).

**Authors' interpretation (pp. 7-10):** higher ReHo/fALFF in default-mode regions predicts lower severity and slower progression; right IFG pars triangularis (Broca's area, linked by the authors to hand movement) and temporal pole regions are tied to Braak's staging; limbic (hippocampus, insula-adjacent) and motor (cerebellum, postcentral) fALFF are also implicated.

## Evaluation and leakage check

**Evaluation:** subject-level leave-one-out outer loop with an inner 10-fold loop for model, hyperparameter and parcellation selection; R2, RMSE, AUC, PPV and NPV; no chance-level baseline, no confidence intervals, and no external test set in this preprint (p. 4).

**Feature selection before the split?** There is no separate feature-selection step; features are regional means plus covariates, and the parcellation is chosen inside the inner loop as described. Z-scoring is per subject. Whether any scaling or encoding was fitted within folds is not stated.

**Same participant in train and test?** No: one scan per subject and a leave-one-subject-out outer loop. Each target uses a different subset of subjects (82, 53, 45, 33).

**Hyperparameters / model selection on test data?** As described, selection happens in the inner loop for every held-out subject. But Table 2 lists a single "best performing model and parcellation" per target, which is not what per-fold selection produces. According to germani2025replication, evaluating each model and parcellation combination separately and reporting the best one inflates the numbers, and the nested scheme exactly as described in the paper gives far lower baseline results (fALFF R2 0.049, ReHo -0.164 under E.1). I have not verified what that scheme gives at years 1 and 2; the replication's default-workflow values there are 0.717 (fALFF) and 0.535 (ReHo) at year 1 and 0.529 and 0.344 at year 2, and its own ablations show R2 falling by more than 0.2 without the baseline score. So the headline baseline and year 4 numbers are likely optimistic.

**Confounds:**
- The baseline MDS-UPDRS is an input for the follow-up models and dominates them (p. 6); the follow-up R2 is therefore largely score autocorrelation. The preprint itself says this feature contributed to high accuracy at the early time points (p. 6); germani2025replication shows R2 drops by more than 0.2 without it or with imaging only.
- Medication: on-medication scores are used, but medication dose and treatment changes during follow-up are not modelled.
- Motion: only ICA-AROMA denoising; no motion statistics or exclusion.
- Site: 8 acquisition sites, no harmonization or site covariate.
- Cohort drift across time points: dropout creates different subsets, and the year 4 subgroup has shorter disease duration (p = 0.03) while the year 1 and 2 subsets start more severe (Table 1).

**Metrics reported:** R2, RMSE, AUC, PPV, NPV; the p-value method is not described.

**Code and data available?** Data: PPMI on application. Code: no statement in the preprint (shared later per germani2025replication).

## Limitations

Authors' own limitations (p. 10): sample size, especially for long-range prediction (n = 33 at year 4), the year 4 subgroup having earlier-stage disease and being slightly younger, and a cohort biased towards Caucasians (95.1%) and the highly educated. My additions: no external validation in the preprint; selection of the "best" model per target; the baseline-score confound; no motion, site or medication analysis; targets are absolute scores rather than change; and regional importances that come from different model types per target and are not tested for stability.

## Connection to my thesis: what is relevant, and for what?

**Relevant information:** the original classical-ML study on PPMI rs-fMRI that germani2025replication reproduces; a clear description of nested CV with model, hyperparameter and parcellation selection; and an example of ROI-mean ReHo/fALFF features with covariates for severity regression, with the baseline-score and selection-optimism issues that my evaluation chapter discusses.

**Used in chapter / section:** Related Work (rs-fMRI prognostic models for PD severity); Discussion (best-model reporting bias and the clinical-baseline confound, together with germani2025replication).

**Used as:** related work and methodological reference. **Not a baseline**: the task is severity regression from regional ReHo/fALFF, not PD vs. control classification and not a deep model; cite the published version (Parkinsonism & Related Disorders 2021), since the preprint lacks the external validation.

## My own thoughts and criticism

- The headline R2 values (0.30 baseline, 0.56 year 1) should be treated as upper bounds. The reported "best" model per target looks like selection on the outer loop, and the honest nested scheme gives near-zero or negative R2 at baseline in the reproduction by germani2025replication.
- At years 1 and 2 the model is mostly predicting this year's score from last year's: the preprint calls the baseline MDS-UPDRS the strongest predictor at year 1 and uses it as an input. The imaging contribution there is small.
- "Progression" is a misnomer. The targets are absolute scores at later time points, and "high-progression" means above the median score at that time point, which mixes baseline severity with change. A change score (follow-up minus baseline) would answer the prognostic question.
- Time points are not comparable: each has a different subset of patients (n falls from 82 to 33), the year 4 group is at an earlier stage, and an apparent drop at year 4 may reflect the sample rather than a longer horizon.
- The anatomical story (default-mode network, Broca's area, temporal pole, Braak staging) rests on single-ROI importances from n = 82 models with strongly correlated neighboring features, different best models per target, and no stability analysis. germani2025replication found that similar R2 is reached through different sets of features. Directions are also inconsistent across time points, e.g. right cerebellar fALFF predicts lower score at baseline but higher at year 4, and the introduction cites right-cerebellar fALFF as positively correlated with severity (p. 2).
- Internal inconsistencies in the preprint:
  - Section 3.1 gives ReHo R2 of 38.0, 46.8, 51.2 and 25.2% and fALFF 23.3, 56.6, 40.2 and 7.5%, while Table 2 and the abstract give 30.4, 45.3, 47.1, 25.5% and 24.2, 55.8, 46.3, 15.2%.
  - The Discussion's NPV range of 80.0-85.7% (p. 7) does not match Table 2 (78.9-84.2%).
  - Three parcellations are announced and 300 = 3 x 100 configurations are searched, but only two are named and tested (p. 4).
  - The abstract says "default motor network" while the Discussion says default mode network.
  - The abstract expands MDS-UPDRS as a "Depression" scale.
  - AUC, PPV and NPV are identical for ReHo and fALFF at year 1, and AUC at year 2.
- A note for my germani2025replication notes: if that note lists the original Year 4 best model, this preprint's Table 2 says SVM / BASC197; check against the published version.
- Strengths I will credit: subject-level nested CV with an inner random search over four model families and the parcellations, an explicit rationale for on-medication scores, public data, and a multivariate approach that is more defensible than univariate correlations.

## Relevant quotes

- Results (p. 6): "Baseline MDS-UPDRS was not found to be an important predictor of year 4 score."
- Paraphrase (abstract, p. 1): the authors state that this is the first time rs-fMRI and machine learning have been combined to predict future disease progression.
- Paraphrase (p. 6): the baseline MDS-UPDRS contributed to the high accuracy at the early time points and became less important at later time points.

## Reading questions

**How can I use this?** As the original classical-ML reference for predicting PD severity from ReHo/fALFF on PPMI, and, together with germani2025replication, as an example of how reported performance depends on model-selection reporting and on the clinical baseline feature.

**Does it do what the authors claim?** Partly. The models predict follow-up scores well, but at years 1 and 2 this is driven by the baseline score; the baseline and year 4 results are modest, probably optimistic, and the anatomical interpretation is not robust.

**Do I understand the results?** Yes: ROI-mean ReHo or fALFF plus clinical covariates feed four regressors under nested leave-one-out CV; R2 is 0.15-0.56 across four time points, highest at years 1 and 2 with the baseline score as a feature; the important regions differ by time point and feature type, and the median-split classification has moderate PPV (61-71%) and NPV (68-84%).
