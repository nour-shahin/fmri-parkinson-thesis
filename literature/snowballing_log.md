# Snowballing log (final, for survey_questions.md)

Status date: 2026-11-29. Forward citation-graph lookup, tool citations, thesis leads and DOI checks are recorded. The citation-graph results below are query-matched candidates, not complete Google Scholar Cited-by totals. The PubMed query and Dzialas supplement remain ACTION items because the project script and supplement file were not available here.

## 1. Search record rows to paste

| Date | Source | Query / seed | Results |
|---|---|---|---|
| ACTION: paste your date | PubMed | ACTION: paste the exact query string from scripts/10_search_literature.py | ACTION: paste the hit count shown by PubMed |
| 2026-11-29 | Forward citation search (citation-graph lookup, one hop) | Cited by: Donisi 2025 (Early classification of functional connectomes in PD) | 1 query-matched citation; 1 candidate screened in (S44, Esposito 2026, early-stage PD connectomes and amino acids). This is not a total Cited-by count. |
| 2026-11-29 | Forward citation search (citation-graph lookup, one hop) | Cited by: Wang 2025 (Classification of neurodegenerative diseases using effective connectivity, systematic review) | 4 query-matched citations; 1 candidate screened as maybe (S45, Fang 2026 radiomics review); 3 off-topic (EEG-only, AD organoids, general DL review). This is not a total Cited-by count. |
| 2026-11-29 | Forward citation search (citation-graph lookup, one hop) | Cited by: Dzialas 2024 (Houston, We Have AI Problem) | 23 query-matched citations; 2 screened as maybe (S46 Ebrahimian Sadabad 2026; S47 Chougar 2026); remaining results were mostly off-topic, broad reviews, commentaries, or non-rs-fMRI modalities. This is not a total Cited-by count. |
| 2026-11-29 | Web search (assistant) | Dzialas 2024 PD ML neuroimaging quality review | 1 seed verified (Mov Disord 2024, 810 hits, 244 included) |
| 2026-11-29 | Web search (assistant) | leakage in connectome ML (Rosenblatt 2024); leakage and reproducibility (Kapoor 2023); best practices for prediction (Poldrack 2020) | 3 gap sources verified |
| 2026-11-29 | Web search (assistant) | MDS clinical diagnostic criteria for PD (Postuma 2015); Nilearn / scikit-learn citation | 2 gap sources verified; both tool citations confirmed on the projects' own citation files |
| 2026-11-29 | Web search (assistant) | rs-fMRI machine learning prodromal PD / iRBD / early detection | 3 candidates (Rolinski 2016, Basaia 2026 npj PD, Nguyen 2021); 2 excluded (abstract only, diffusion MRI) |
| 2026-11-29 | Web search (assistant) | systematic review rs-fMRI ML classification PD generalizability | 4 reviews and critiques found (Mei 2021, Teng 2023, Cwiek 2021 "Feeding the machine", Huf 2014) |
| 2026-11-29 | Web search / academic metadata lookup | verification pass on candidate DOIs, venues and missing authors | Verified DOI and venue corrections are in screening_sheet_final.csv; Mei published as Front Aging Neurosci 13:633752; Berg end page confirmed 1600-1611 |
| 2026-11-29 | Web search (assistant) | thesis search (resting-state fMRI, Parkinson, machine learning) | 4 theses recorded (see section 2b). Note: oatd.org refused automated access; the four were found through institutional repositories and eTheses services instead, so say so in the limitations |
| 2026-11-29 | Reference lists (read from the PDFs of the 10 notes) | backward snowballing from Donisi, Wang, Guo, Qin, Shi, Solana-Lavalle | 26 candidates, in screening_sheet_final.csv |
| ACTION | Dzialas 2024 supplementary file | filter the 244 studies to rs-fMRI + PD vs HC | The article body states the split but the per-study table is in the Supplementary Materials (sections M3, M4, tables S1-S2), which are served behind the Wiley article page, not PMC. Open the DOI 10.1002/mds.30002, scroll to "Supporting Information", download the supplementary PDF/xlsx, then filter on modality = resting-state fMRI and outcome = PD vs HC |

After adding the forward-citation candidates: 47 candidates in total, 16 yes, 12 provisional yes, 14 maybe, 4 no, and 1 yes (IC4 only). These include provisional items that still need full-text screening. Aim for 20-30 final sources.

## 2. Gap coverage

| Gap | Sources chosen | Status |
|---|---|---|
| PD diagnosis | Postuma 2015 (10.1002/mds.26424, Mov Disord 30(12):1591-1601); Berg 2015 prodromal (10.1002/mds.26431, Mov Disord 30(12):1600-1611) | verified in full, end page 1611 confirmed |
| rs-fMRI and connectivity basics | Friston 2011 (10.1089/brain.2011.0008); Tinaz 2021 (10.1007/s11910-021-01111-4); Ji 2018 (10.1148/radiol.2018172183) | DOIs taken from the Wang and Guo reference lists; background citing only, no full read needed |
| Cross-validation and leakage | Poldrack 2020; Rosenblatt 2024; Kapoor 2023; Scheinost 2019 (10.1016/j.neuroimage.2019.02.057); Varoquaux et al. (10.1016/j.neuroimage.2016.10.038, NeuroImage 145 Pt B:166-179) | all verified. Cite Varoquaux as 2016 online; if the final bibliography uses the print-issue year, use that consistently |
| Tools | Abraham 2014 (10.3389/fninf.2014.00014); Pedregosa et al. 2011 (JMLR 12(85):2825-2830, no DOI) | both verified against Nilearn's CITATION.cff and the scikit-learn "Citing scikit-learn" page. Abraham 2014 IS the Nilearn citation, so S13 merges into S11 |
| Early prediction / Q6 | Rolinski 2016 (10.1093/brain/aww124); Basaia et al. 2026 (10.1038/s41531-026-01477-7, balanced accuracy 71.0% HC vs PD, over 80% HC vs iRBD); Dehsarvi 2018 thesis (75.2% prodromal vs HC) | verified; Q6 now has three sources plus Guo and Germani from the notes |

## 2b. Theses found (fills the thesis gap)

| Thesis | Institution | Why it is useful |
|---|---|---|
| Dehsarvi, A. (2018). Classification of resting-state fMRI using evolutionary algorithms: towards a brain imaging biomarker for Parkinson's disease. PhD thesis, University of York (White Rose eTheses, eprint 20884) | York | Closest thesis to your topic; classifies prodromal PD vs HC (75.2%), PD vs prodromal (85.9%), PD vs HC (92.1%); useful for Q6 and for how a thesis structures this state of the art |
| Galdi, P. (2017/2018). Building functional neuromarkers from resting state fMRI to describe physiopathological traits. PhD thesis, University of Salerno | Salerno | Clustering and feature-selection methods for rs-fMRI neuromarkers including PD; useful for your Q2 methods section |
| Lin, S.-J. (2018). Advanced network analysis of resting-state functional connectivity to probe executive function in Parkinson's disease and multiple sclerosis. PhD thesis, University of British Columbia | UBC | Graph-theoretical, static and dynamic rsFC in PD using PPMI plus two UBC cohorts; useful for the Q1 dataset discussion |
| BME repository thesis (2017). New approaches for fMRI functional connectivity analysis based on Dynamic Time Warping and machine learning. Budapest University of Technology and Economics | BME | rsFC descriptors with DTW plus CNN classification; marginal for PD, useful only as a methods aside |

## 3. Issues in survey_questions.md worth fixing

1. IC rule: "IC1 and IC2, or IC4" lets Wang 2025 in through IC4 only, although 15 of its 16 studies are EC1 (EEG/MEG) or EC3 (AD). State this as a documented exception.
2. Boutet 2021 falls under EC2 (DBS). Your EC2 keeps such work only as related work if the methodology is instructive; write that decision in the file.
3. IC5 asks for venue quality but papers.csv has no venue column. Add `venue` and `venue note`; every venue cell in screening_sheet_final.csv is now filled, so copy them across.
4. Replace "see scripts/10_search_literature.py" with the actual PubMed query string and the search date; a placeholder row is at the top of section 1.
5. Reconcile the screening record: it says 15 kept and 8 undecided, while the sheet now has 47 candidates (29 yes, 14 maybe, 4 no).
6. Q6 is now covered by Rolinski 2016, Basaia et al. 2026, Dehsarvi 2018 and Zhang 2022; write that sentence in.
7. Add to the limitations: no Scopus, Web of Science or Embase; forward snowballing done through a citation-graph lookup rather than a Google Scholar session, so counts may differ slightly from Scholar's; oatd.org refused automated access so thesis coverage came from institutional repositories; screening by one or two people.
8. Dzialas: state that the 244 studies were filtered to the rs-fMRI PD-vs-HC subcategory for this survey, and cite the subcategory counts (244 studies, 284 subcategory entries, 327 study aims) rather than a single flat number.

## 4. Verification corrections (2026-11-29)

- S07 Scheinost 2019: DOI 10.1016/j.neuroimage.2019.02.057, NeuroImage 193:35-45.
- S08 Varoquaux: exists, but the print year is 2016 (online 2016; NeuroImage 145 Pt B:166-179), not 2017. DOI 10.1016/j.neuroimage.2016.10.038. Recommend keeping despite overlap with Poldrack 2020.
- S10 Berg 2015: full range 1600-1611.
- S14 fMRIPrep: 10.1038/s41592-018-0235-4, Nat Methods 16:111-116 (2019 print, 2018 online).
- S16 npj PD 2026: Basaia et al.; balanced accuracy 71.0% HC vs PD, up to 71.9% middle-stage PD, over 80% HC vs iRBD; n = 771 (423 PD, 144 iRBD, 204 HC); subject-wise k-fold CV.
- S18 Mei: published version is Mei, Desrosiers and Frasnelli (2021), Front Aging Neurosci 13:633752, DOI 10.3389/fnagi.2021.633752; cite the journal version, not arXiv.
- S20 Cwiek et al., Netw Neurosci 6(1):1-20 (2021 online, 2022 print); 250 studies reviewed, lockbox performance about 13% lower than CV-only, lockbox used in only 16% of studies.
- S21 Huf et al., Front Hum Neurosci 8:502.
- S22 Xu 2023: DOI 10.1016/j.neuroscience.2022.11.022; 96.4% comes from multi-region classification on open databases.
- S23 Chen 2015: DOI 10.1371/journal.pone.0124153; 21 PD / 26 HC, 93.62% with LOOCV.
- S24 Long 2012: DOI 10.1371/journal.pone.0047714; 19 early PD / 27 HC, 86.96% with LOOCV; rs-fMRI features plus structural volumes, so multimodal.
- S25 Rubbert 2019: DOI 10.1259/bjr.20180886; 42 PD / 47 HC, nested CV, mean outer-fold accuracy 76.2%, sensitivity 81%, specificity 72.7%.
- S26 Shi 2022: DOI 10.3389/fnagi.2022.806828; authors Shi DS, Zhang H, Wang G, et al.
- S27 Cao 2020: DOI 10.3389/fnins.2020.00751; 50 HC / 70 PD; 100% only in training, 85% in the test set. Say this when using it as a reliability case.
- S28 Hou: DOI 10.1002/hbm.26110; online 2022, print 44(3):901-913 (2023). Pick one year and keep it.
- S32 Tahmasian 2015: DOI 10.1016/j.cortex.2015.08.005, Cortex 73:80-105.
- S38 Kazeminejad 2017: DOI 10.1109/AISP.2017.8324124; authors Kazeminejad, Golbabaei, Soltanian-Zadeh; n = 37 (19 PD / 18 HC), 94.59% LOO.

## 5. Next steps

1. ACTION: paste the PubMed query string and hit count into row 1.
2. ACTION: download the Dzialas supplementary table and filter to rs-fMRI PD-vs-HC; log the resulting count.
3. Read the 12 provisional "yes" items, write each note, add its papers.csv row (with venue), move its DOI into dois.txt, then flip it to "yes".
4. Decide the eight open maybes: S08 (recommend keep), S18 Mei (keep the journal version), S19 Teng (skim PD section), S21 Huf (skim), S24 Long (decide), S29 Pang 2021, S30 Pang 2022, S38 Kazeminejad (recommend drop to "no"), S45-S47 (skim).
5. Merge the new bib entries into references.bib as one final edit; do not rerun 11_make_bib.py.
6. Apply the eight survey_questions.md fixes in section 3.
