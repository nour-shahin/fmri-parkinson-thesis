# Literature survey: questions and criteria

Thesis topic: Leveraging fMRI Data for Early Prediction of Parkinson's Disease

This file doubles as the optional appendix "Bibliographic search method" of the survey (databases, search terms, inclusion/exclusion criteria, limitations). The six questions below are the analysis questions used to compare the papers. They are not the thesis research questions; those are defined in survey_outline.md (block 4).

## Aim of the survey

To establish which approaches exist for classifying Parkinson's disease (PD) from resting-state fMRI, how reliable the reported results are, and which gap the thesis addresses.

## Survey questions

| ID | Question | Answered in |
|---|---|---|
| Q1 | Which datasets are used for PD vs. healthy-control classification with resting-state fMRI, and how large and how accessible are they? | Datasets section |
| Q2 | How is the data preprocessed, and which features are extracted (atlas, connectivity measure, other)? | Preprocessing and features section |
| Q3 | Which machine learning algorithms are applied, and how do they compare? | Methods section |
| Q4 | How are the models validated (cross-validation type, split by participant, independent test set, metrics)? | Evaluation section |
| Q5 | How large are the reported results, and which factors weaken them (small samples, scanner differences, class imbalance, data leakage)? | Evaluation and reliability section |
| Q6 | Has early-stage detection or prediction of future disease been attempted, and with which data? | Early-stage section |

## Inclusion criteria (a source must meet at least IC1 and IC2, or IC4)

- IC1: Parkinson's disease is the studied condition.
- IC2: Resting-state fMRI (or functional connectivity derived from it) is the main data.
- IC3: Machine learning classification or prediction is applied (patients vs. controls, stages, or progression).
- IC4: The source provides necessary background for the thesis: a dataset description, a review, an evaluation or reproducibility study, or documentation of a tool used in the thesis.
- IC5: Peer-reviewed publication or established preprint. Preferably published in the last 5-10 years; older papers are kept when they are foundational. The quality of the venue (journal reputation, impact factor) is noted for each source.

## Exclusion criteria

- EC1: Other modalities as the main data (EEG, MEG, fNIRS, gait sensors, voice, PET without fMRI).
- EC2: Studies on deep brain stimulation outcomes or drug effects only, without relevance to diagnosis or classification (kept only as related work if the methodology is instructive).
- EC3: Studies of other conditions (for example REM sleep behavior disorder, Alzheimer's) without a PD comparison.
- EC4: Studies focused on symptoms only (depression, freezing of gait, hallucinations) without a classification component.
- EC5: Conference abstracts and proceedings volumes without a full paper.

### Documented exceptions

- Wang et al. 2025 (effective-connectivity review) is kept through IC4 only: 15 of its 16 included studies are EC1 (EEG/MEG) or EC3 (AD, MCI) work. It is used as a field-level evaluation critique, not as PD-fMRI evidence.
- Boutet et al. 2021 (fMRI-guided DBS programming) falls under EC2. It is kept as related work because its evaluation design (held-out and blinded cohorts) is instructive; it is not a baseline for PD-vs-healthy classification.
- Guo et al. 2022 (stage 1 vs. 2) and Germani et al. 2025 (progression regression) are PD-only tasks. They are kept for Q4-Q6, not for Q1-Q3 comparisons with PD-vs-HC accuracy.

## Search record

| Date | Source | Query | Results |
|---|---|---|---|
| ACTION: paste date | PubMed | ACTION: paste the exact query string from scripts/10_search_literature.py | 87 unique papers (ACTION: confirm the raw hit count) |
| 2026-11-29 | Citation-graph lookup (forward, one hop) | Cited by: Donisi 2025 | 1 query-matched citation (S44) |
| 2026-11-29 | Citation-graph lookup (forward, one hop) | Cited by: Wang 2025 | 4 query-matched citations; 1 candidate (S45) |
| 2026-11-29 | Citation-graph lookup (forward, one hop) | Cited by: Dzialas 2024 | 23 query-matched citations; 2 candidates (S46, S47) |
| 2026-11-29 | Reference lists of the notes' PDFs | backward from Donisi, Wang, Guo, Qin, Shi, Solana-Lavalle | 26 candidates |
| 2026-11-29 | Web search | Dzialas 2024 seed check; leakage and best-practice sources; PD diagnostic criteria | 6 background sources verified |
| 2026-11-29 | Web search | rs-fMRI machine learning, prodromal PD / iRBD / early detection | 4 candidates (Rolinski 2016, Basaia 2026, Nguyen 2021, S48); 2 excluded (conference abstract, diffusion MRI) |
| 2026-11-29 | Web search | systematic reviews of rs-fMRI ML in PD and generalizability | 4 reviews and critiques (Mei 2021, Teng 2023, Cwiek 2021, Huf 2014) |
| 2026-11-29 | Web search / theses repositories | rs-fMRI, PD, machine learning theses | 4 theses recorded (Dehsarvi 2018 York, Galdi Salerno, Lin 2018 UBC, BME Budapest 2017); oatd.org blocked automated access |
| 2026-11-29 | Dzialas 2024, Tables 3 and 4 (extracted by the student) | rs-fMRI studies, PD vs HC and PD vs atypical parkinsonism | 21 rows (17 PD vs HC, 4 PD vs APS), see dzialas_rsfmri_filtered.csv; 3 passed all five quality criteria, 1 used an external test set, 2 used PPMI; completeness against the full supplement not verified |

## Screening record

Screened by title and journal in search_results.csv (column keep). 15 sources kept, 8 undecided, remaining papers excluded by EC1-EC5.

Snowballing and gap-filling candidates are screened in screening_sheet.csv: 51 rows, of which 30 are proposed "yes" (including provisional), 16 "maybe", 4 "no" and 1 merged. A provisional "yes" is confirmed only after the full text has been read and a note written. Target: 20-30 final sources.

## Limitations of the search

- One main database (PubMed) plus snowballing; no Scopus, Web of Science or Embase.
- English-language sources only; results depend on the search terms used.
- Forward snowballing used a citation-graph lookup, not a full Google Scholar session; the numbers are query-matched citations, not complete Cited-by totals.
- oatd.org refused automated access; thesis examples came from institutional repositories and eTheses services.
- Screening decisions are proposals by one or two reviewers; recent 2026 candidates (S44-S47) were not verified beyond title and venue.
