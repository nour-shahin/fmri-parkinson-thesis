---
title: "Resting-state fMRI and machine learning for Parkinson's disease: what the evidence supports, and what it does not"
bibliography: references.bib
---

> **Draft v1.** Citations are pandoc style, `[@citekey, p. N]`, and every page number is taken from `papers.csv` (page numbers of the cited paper). Statements marked *(tally)* are counts over `papers.csv` and can be re-derived from it. Nothing here relies on a source that has no note and no matrix row.

## 1. Scope and evidence base

This survey covers 17 sources that were read in full and entered in the comparison matrix: 15 primary studies and 2 systematic reviews [@wang2025review; @dzialas2024houston]. Thirteen of the 17 were published in 2021 or later *(tally)*. One primary study was read as its bioRxiv preprint [@nguyen2021trajectory]; the published article is reported to add external validation and leave-one-site-out CV, which was not checked, so statements about that study's validation describe the preprint. The primary studies are a purposive set, not a random sample of the field, so every statement below is about "the studies reviewed here".

For breadth, the survey adds 21 rs-fMRI rows taken from Tables 3 and 4 of the Dzialas review, which assessed 244 studies found through 810 PubMed hits [@dzialas2024houston, p. 5]. rs-fMRI accounts for about 10% of the PD-vs-HC modalities in that review [@dzialas2024houston, p. 7]. The performance figures in those rows are as reported by Dzialas and were not re-checked against the original papers. Five studies appear both in the matrix and in those rows (Rubbert, Shi 2022, Cao, Xu, Long), and three rows share one 59/41 dataset (Shi 2021, Shi 2022 twice), so the 21 rows are fewer than 21 independent studies.

The search and screening procedure is described in `literature/search_method_appendix.md`.

## 2. What the studies measure

All primary studies use clinical diagnosis as the reference label. The authors themselves list the absence of autopsy confirmation as a limitation [@rubbert2019ml, pp. 6-7].

The reviewed studies derive features from four families:

- **Functional connectivity** between regions or networks: all-ROI-pair connectivity [@badea2017reproducibility, pp. 5-6], between-network connectivity from group ICA [@rubbert2019ml, p. 3], and seed-based connectivity of the subthalamic nucleus [@qin2025stn, p. 3].
- **Graph measures** computed on connectomes [@donisi2025connectomes, p. 6].
- **Local-activity maps** such as ALFF, fALFF and ReHo [@li2024pdarnet, p. 4; @nguyen2021trajectory, p. 4; @germani2025replication, pp. 10-11; @shi2022radiomics, pp. 3-4].
- **Raw or lightly processed signals**: ROI time series [@guo2022lstm, p. 3], voxel-wise spectral features [@neehal2020prediction, p. 3] and 2D image slices [@patil2024scannerbias, p. 9]. Two further studies use fractal or engineered features [@xu2023topological, p. 3; @solanalavalle2024causalforest, p. 4].

Preprocessing differs enough that results are not like-for-like. Pipelines include DPABI [@qin2025stn, p. 2; @shi2022radiomics, pp. 2-3; @xu2023topological, p. 3; @li2024pdarnet, p. 4], FSL [@badea2017reproducibility, p. 5; @rubbert2019ml, p. 3; @patil2024scannerbias, p. 9], fMRIPrep [@donisi2025connectomes, p. 5; @solanalavalle2024causalforest, p. 4], C-PAC [@nguyen2021trajectory, p. 4], CONN [@guo2022lstm, p. 3] and SPM12 [@boutet2021dbs, p. 11]. Global-signal regression is applied in one study [@shi2022radiomics, pp. 2-3] and explicitly not applied in another [@guo2022lstm, p. 3]. Atlases range from 90 to 950 regions [@badea2017reproducibility, pp. 5-6] to none at all [@patil2024scannerbias, p. 9; @li2024pdarnet, p. 4].

## 3. Data and sample size

### 3.1 Datasets

Ten of the 15 primary studies use PPMI *(tally)* [@badea2017reproducibility, p. 4; @germani2025replication, pp. 5-8; @nguyen2021trajectory, p. 3; @guo2022lstm, p. 3; @patil2024scannerbias, p. 8; @qin2025stn, p. 2; @solanalavalle2024causalforest, p. 3; @xu2023topological, p. 2; @neehal2020prediction, p. 2; @li2024pdarnet, p. 3]. Four others use a single site or scanner [@boutet2021dbs, p. 2; @donisi2025connectomes, pp. 3-4; @rubbert2019ml, p. 3; @szewczykkrolikowski2014basal, p. 3], and one pools three datasets [@shi2022radiomics, p. 2]. The same public datasets recur: NEUROCON and Tao Wu appear in both Badea and Qin [@badea2017reproducibility, p. 4; @qin2025stn, p. 4], so results on them are not independent confirmations.

PPMI offers few healthy controls. The PPMI control arms in these studies hold 18 to 24 subjects [@badea2017reproducibility, p. 4; @qin2025stn, p. 4; @xu2023topological, p. 2; @patil2024scannerbias, p. 8; @solanalavalle2024causalforest, p. 3], with 44 in one study [@li2024pdarnet, p. 3]. Even a single-centre study has 112 PD against 17 controls [@donisi2025connectomes, pp. 3-4]. Two studies enlarge the control group from other sources: 215 of 234 controls come from NIFD in one [@patil2024scannerbias, pp. 8, 11], and 204 of 226 control images come from FCP in the other, with controls younger and from other sites [@solanalavalle2024causalforest, pp. 3, 14]. In both, diagnosis is confounded with data source.

### 3.2 What "n" counts

Nominal sample size often counts scans rather than subjects. One study has 217 images from 68 patients [@solanalavalle2024causalforest, p. 3]. Another treats follow-up visits as independent subjects [@patil2024scannerbias, p. 8]. A third balances 17 controls up to 112 with SMOTE [@donisi2025connectomes, pp. 6-7]. In the Dzialas rows, one study (n = 376) counts samples and its subject count is unclear [@dzialas2024houston, Table 3]. Sample sizes are therefore not comparable across papers unless the unit is stated.

### 3.3 Sample size and reported accuracy

Among the 15 Dzialas PD-vs-HC rows with a usable subject count (median n about 100), reported accuracy falls as n rises (Table 1). Spearman's rho is -0.47 (p about 0.08), which is not significant at this n.

| Subjects | Rows | Mean reported accuracy | Range |
|---|---|---|---|
| under 75 | 5 | 87.6% | 80-97% |
| 75-124 | 7 | 84.0% | 76-96% |
| 125 or more | 3 | 77.7% | 75-80% |

Table 1. Reported accuracy by sample size, Dzialas Table 3 rows (PD vs HC; two rows excluded: accuracy unclear, and n counted in samples). Source: `dzialas_rsfmri_filtered.csv`.

The trend shows that small studies report higher numbers. It does not show that accuracy is a function of n, because small studies also tend to have the least rigorous validation (Section 5).

## 4. Models

Classical models are the main classifier in 11 of the 15 primary studies *(tally)*: SVM and naive Bayes [@badea2017reproducibility, p. 10], LDA [@boutet2021dbs, p. 11], tree ensembles [@donisi2025connectomes, p. 7], regularized and ensemble regression [@germani2025replication, p. 12; @nguyen2021trajectory, p. 4], linear SVM [@qin2025stn, p. 3], SVM-RFE [@shi2022radiomics, pp. 4-6], logistic regression and XGBoost [@solanalavalle2024causalforest, pp. 5-6], RBF-SVM [@neehal2020prediction, p. 3], boosted logistic regression [@rubbert2019ml, pp. 1, 4] and a one-feature threshold [@szewczykkrolikowski2014basal, pp. 3-4]. In the Dzialas rows SVM is the best model in 16 of 21 rows, with one row each for DNN, graph CNN, random forest, logistic regression and boosted logistic regression [@dzialas2024houston, Tables 3-4].

Four primary studies use deep models: an LSTM [@guo2022lstm, p. 4], decorrelated CNNs [@patil2024scannerbias, pp. 10-13], a dual-branch 3D ResNet [@li2024pdarnet, pp. 5-7] and a DNN on a UMAP embedding [@xu2023topological, pp. 3, 5]. Their results span a wide range:

- The CNNs reach 59.4% balanced accuracy at slice level and 66.7% at subject level on imbalanced PPMI data [@patil2024scannerbias, pp. 15-16].
- The LSTM reaches 0.716 accuracy within PD, where a majority-class guess gives 66.7% (56 of 84) [@guo2022lstm, pp. 3, 6].
- The 3D ResNet reaches 0.916 accuracy on re-splits of one cohort, whose test set is 30 PD and 13 HC [@li2024pdarnet, pp. 4, 7].
- The DNN reaches 96.4%, but the dataset behind that figure is not stated [@xu2023topological, pp. 1, 5].

Direct comparisons inside one study are few and use default settings. In one, an extra-trees classifier scores 96.7% accuracy against 75.3% for the SVM and 62.3% for the MLP [@donisi2025connectomes, pp. 8, 11]. In another, the LSTM beats a random forest by 0.716 to 0.586 [@guo2022lstm, p. 6]. The evidence therefore does not support a claim that one model family is better. Where deep models score highest, validation is also weakest, so family and rigor are confounded.

## 5. Validation and leakage

### 5.1 How the reviewed studies validate

Table 2 counts the leakage items extracted for each of the 15 primary studies (the two reviews are excluded).

| Item | yes | unclear | no |
|---|---|---|---|
| Feature selection before the split | 1 | 8 | 6 |
| Same participant in train and test | 1 | 4 | 10 |
| Tuning on test data | 1 | 8 | 6 |
| Independent test set | 4 | n/a | 11 |

Table 2. Leakage flags, 15 primary studies *(tally of `papers.csv`)*. For the first three items "yes" means the problem is present. For the last item "yes" means an independent test set exists.

Twelve of the 15 studies have at least one "yes" or "unclear" on the first three items; three are clean on all of them [@badea2017reproducibility; @guo2022lstm; @rubbert2019ml]. "Unclear" mostly means the paper does not report enough to tell, which is itself a reporting problem. The one study read as a preprint has no external test in that version [@nguyen2021trajectory, p. 4]. Of the four studies with an independent test set, only two test on a different dataset with both classes [@badea2017reproducibility, p. 10; @qin2025stn, p. 3]. In one of the others the test groups come from the same institution [@boutet2021dbs, pp. 2, 11], and in the other the validation cohort has 13 PD and no controls [@szewczykkrolikowski2014basal, p. 4].

The Dzialas review reports the same picture across the field: 20% of studies pass all five of its minimal quality criteria, 49% pass the no-leakage criterion, and 7% of aims use an external test set, with accuracy about 5% lower [@dzialas2024houston, p. 8]. In the 21 extracted rs-fMRI rows, 3 pass all five criteria and 1 has an external test set [@dzialas2024houston, Tables 3-4].

### 5.2 Reported accuracy tracks the validation design

The five highest headline numbers among the primary studies are 100% [@neehal2020prediction, p. 4], 97.6% [@solanalavalle2024causalforest, p. 8], 96.7% [@donisi2025connectomes, p. 8], 96.4% [@xu2023topological, p. 1] and 91.6% [@li2024pdarnet, p. 7]. None has an independent test set, and each has at least one leakage item answered "yes" or "unclear". For the first, the second-year scan of a subject is in training and the first-year scan of the same subject is in testing [@neehal2020prediction, pp. 3-4].

The three studies that are clean on all leakage items report much lower numbers: about 50% cross-dataset accuracy [@badea2017reproducibility, pp. 15-16], 71.6% [@guo2022lstm, p. 6] and 76.2% under nested cross-validation [@rubbert2019ml, p. 4]. These tasks differ (cross-dataset transfer, staging within PD, PD vs HC), so this is a pattern and not a ranking. Other nested designs give 78.1% [@shi2022radiomics, p. 7]. The original study reports a single best model and parcellation per target, with baseline R² of 0.304 (ReHo) and 0.242 (fALFF) [@nguyen2021trajectory, p. 6]. One replication that applies nested CV and permutation tests obtains 0.124 and 0.205 with its default workflow [@germani2025replication, p. 19], and under the original nested scheme R² drops to near zero or below [@germani2025replication, p. 23]. The same study quantifies the inflation from reporting the best model on the same results [@germani2025replication, pp. 22-23], so the original's headline values are likely optimistic. A discovery-then-validate design shows the same gap on a small scale: in-sample AUC 0.972 against 11 of 13 PD detected in a validation cohort without controls [@szewczykkrolikowski2014basal, p. 4].

The Dzialas data shows a smaller effect: studies with leakage report 87.5% against 84.6% accuracy, which is not significant after correction [@dzialas2024houston, p. 8].

### 5.3 External tests

Where external tests exist they point in different directions. Training on one dataset and testing on the other two gives a mean accuracy of 0.497 (range 0.225 to 0.70), against 0.51 to 0.66 for random splits within one dataset [@badea2017reproducibility, pp. 15-16]. Another study reports 89.1% accuracy and AUC 0.931 on an external dataset, using seed-based STN connectivity and harmonization fitted on pooled sites [@qin2025stn, pp. 3-4]. Its external datasets include NEUROCON and Tao Wu, the same datasets on which the first study found no transfer [@qin2025stn, p. 4; @badea2017reproducibility, p. 11]. The features and harmonization differ between the two, so this is not a contradiction, but it is the clearest open question about cross-site generalization in the reviewed set. The Qin paper also reports different numbers in its Results and Discussion [@qin2025stn, pp. 4-5].

### 5.4 Scanner and data source as shortcuts

One study shows the risk directly. A baseline CNN reaches 94.7% at subject level on a two-protocol task while classifying the scanner protocol with 100% accuracy; the de-biased variants fall to 65.8-83.1% [@patil2024scannerbias, pp. 17-18]. All its PD subjects come from PPMI and most controls from NIFD [@patil2024scannerbias, pp. 8, 11]. Dzialas reports a similar circularity in SPECT, where 15 of 17 studies used PPMI [@dzialas2024houston, p. 8]. Of the primary studies, only one harmonizes across sites [@qin2025stn, p. 3], and another pools three scanners without harmonization [@shi2022radiomics, p. 2].

### 5.5 Practices that reduce optimism

The reviewed studies show several workable practices:

- nested cross-validation with permutation tests [@shi2022radiomics, pp. 5-6; @germani2025replication, pp. 12-14];
- subject-level splits and windowing with subject-level voting [@guo2022lstm, p. 5];
- reporting the majority-class rate, which exposes weak results [@guo2022lstm, p. 3; @li2024pdarnet, p. 4];
- scanner classification accuracy as a bias check [@patil2024scannerbias, pp. 17-18];
- the five Dzialas criteria as a reporting checklist [@dzialas2024houston, p. 4].

## 6. Early-stage detection

Work labelled "early" in the reviewed set falls into three groups, and none of them predicts later disease.

- **Early or drug-naive PD against controls.** One study classifies 112 drug-naive PD against 17 controls with repeated 10-fold CV and no external test, reaching 96.7% accuracy [@donisi2025connectomes, pp. 3-4, 7-8]. Another uses 8 early-stage PPMI subjects with no controls, and the same subject appears in training and testing [@neehal2020prediction, pp. 2-4].
- **Staging within PD.** One study separates Hoehn and Yahr stage 1 from stage 2 (84 PPMI subjects) at 71.6% accuracy against a 66.7% majority rate [@guo2022lstm, pp. 3, 6].
- **Severity trajectories.** The original study predicts the MDS-UPDRS at baseline and at Years 1, 2 and 4 from ReHo or fALFF plus clinical covariates, with R² up to 0.56 at Year 1 [@nguyen2021trajectory, pp. 4, 6]. The baseline score is an input and is named the strongest predictor at Year 1 [@nguyen2021trajectory, p. 6]. Its replication notes that Year 1 and 2 prediction is largely clinical autocorrelation [@germani2025replication, pp. 19-20].

None of the 15 primary studies predicts conversion prospectively, and none uses a prodromal cohort. The 21 extracted Dzialas rows come from Tables 3 and 4 only, and all have PD vs HC or PD vs atypical parkinsonism as the outcome [@dzialas2024houston, Tables 3-4]. A recent systematic review of effective connectivity and ML includes one PD-only study and one AD+PD study among its 16 [@wang2025review, p. 4]. So rigorous early prediction of PD from rs-fMRI is, in the reviewed evidence, largely untested.

## 7. Gaps and implications

1. **No prospective early-prediction evidence** in the reviewed set (Section 6).
2. **No shared external benchmark.** Public datasets are reused across papers, PPMI controls are few, and the only cross-dataset tests disagree (Sections 3.1, 5.3).
3. **Reporting is too thin to audit.** Most studies leave at least one leakage item unclear (Section 5.1).

For a new study, the evidence above supports these design choices:

- split by subject, not by scan [@neehal2020prediction, pp. 3-4; @patil2024scannerbias, p. 8];
- tune inside nested folds and add permutation tests [@shi2022radiomics, pp. 5-6; @germani2025replication, pp. 12-14];
- report one pre-specified model and parcellation per target, not the best of several on the same outer folds [@germani2025replication, pp. 22-23; @nguyen2021trajectory, p. 6];
- report the majority-class rate and balanced accuracy [@guo2022lstm, p. 3; @patil2024scannerbias, p. 15];
- state whether n counts subjects or scans (Section 3.2);
- test on a dataset from another site and report how well the scanner can be predicted from the features [@badea2017reproducibility, p. 10; @patil2024scannerbias, pp. 17-18];
- interpret accuracy against the labels' limits, since all labels are clinical diagnoses [@rubbert2019ml, pp. 6-7].

## 8. Limitations of this survey

- The 15 primary studies are not a random sample, and the counts in Tables 1 and 2 describe this set only.
- Table 1 relies on figures reported by Dzialas and was not checked against the original papers.
- Search covered PubMed plus snowballing and AI-assisted web searches; there was no search of Scopus, Web of Science or Embase. Forward snowballing used a citation-graph lookup and not a Google Scholar session, so counts may differ from Scholar's. One thesis repository (oatd.org) refused automated access, so thesis coverage came from institutional repositories.
- Candidate studies on prodromal and early disease were found during snowballing but were not read in full, and are therefore not used as evidence here (see the appendix).
- One primary study (Nguyen) is read as a preprint; its numbers and validation description may differ in the published article.
- "Unclear" in a leakage flag means "not reported", not "present".

## References

::: {#refs}
:::
