# Appendix A: Search method

Status date of the underlying log: 2026-11-29. Items in **[FILL]** brackets could not be completed from the files available here and must be pasted from your repo before submission.

## A.1 Sources searched

| Date | Source | Query or seed | Result |
|---|---|---|---|
| **[FILL date]** | PubMed (via `scripts/10_search_literature.py`) | **[FILL: paste the exact query string from the script]** | 87 records returned by the script (check against the hit count PubMed shows for the same query) |
| 2026-11-29 | Backward snowballing (reference lists read from the PDFs) | Donisi, Wang, Guo, Qin, Shi, Solana-Lavalle | 26 candidates |
| 2026-11-29 | Forward snowballing (citation-graph lookup, one hop) | Cited by Donisi 2025 | 1 query-matched citation, 1 candidate screened in |
| 2026-11-29 | Forward snowballing (same method) | Cited by Wang 2025 | 4 query-matched citations: 1 maybe (radiomics review), 3 off-topic |
| 2026-11-29 | Forward snowballing (same method) | Cited by Dzialas 2024 | 23 query-matched citations: 2 maybe, the rest off-topic, broad reviews, commentaries or non-rs-fMRI |
| 2026-11-29 | AI-assisted web search | Dzialas 2024 seed check | 1 seed verified (Mov Disord 2024, 810 hits, 244 studies included) |
| 2026-11-29 | AI-assisted web search | Gap sources: leakage and reproducibility, diagnostic criteria, tool citations | 5 background sources verified; not read in full and not used as evidence in the survey |
| 2026-11-29 | AI-assisted web search | rs-fMRI ML in prodromal PD, iRBD and early detection | 3 candidates found (2 excluded: abstract only, diffusion MRI); candidates not read in full |
| 2026-11-29 | AI-assisted web search | Systematic reviews and critiques of rs-fMRI ML classification in PD | 4 reviews and critiques found; not read in full |
| 2026-11-29 | AI-assisted web search and metadata lookup | DOI, venue and author verification for candidates | Corrections applied in the screening sheet |
| 2026-11-29 | Thesis search | resting-state fMRI, Parkinson, machine learning | 4 theses recorded (York, Salerno, UBC, Budapest); not used as evidence |
| 2026-11-29 | Dzialas 2024 tables | Rows with rs-fMRI among the PD-vs-HC (Table 3) and PD-vs-APS (Table 4) studies | 21 rows extracted (`literature/dzialas_rsfmri_filtered.csv`) |

"Citation-graph lookup" counts are query-matched candidates, not complete Cited-by totals. Web searches were run with an AI assistant; every result used in the survey was checked against the paper itself (see A.4).

## A.2 Inclusion and exclusion criteria

**[FILL]** Paste IC1-IC5 and EC1-EC3 verbatim from `survey_questions.md`. The log refers to these points, which should be stated here as they appear there:

- IC4 admitted Wang 2025 although 15 of its 16 studies are EEG/MEG or Alzheimer's work; state this as a documented exception.
- EC2 (deep brain stimulation) was applied as "keep only as related work if the methodology is instructive", which is why Boutet 2021 is in the set; state that decision here.
- IC5 refers to venue quality; `papers.csv` now has `venue` and `venue note` columns (factual type only, no quality rating).

## A.3 Screening flow

| Stage | Count | Note |
|---|---|---|
| PubMed records from the script | 87 | query and date **[FILL]** |
| Candidates after backward and forward snowballing and web checks | 47 in total | 16 yes, 12 provisional yes, 14 maybe, 4 no, 1 yes (IC4 only) |
| Read in full, with a note, a matrix row and a bib entry | 17 | 15 primary studies, 2 systematic reviews |
| Provisional yes and maybe candidates not read | **[FILL]** | the log's 12 provisional yes and 14 maybe, minus any read since (Nguyen 2021 has now been read); not used as evidence |

**[FILL]** The log does not record how the 87 PubMed records map to the 47 candidates, or the exclusion reasons by criterion. Add a line for each stage in the same table if you want a PRISMA-style flow.

The 17 included sources: 13 were published in 2021 or later and 4 earlier (2014, 2017, 2019, 2020). The earlier ones are kept for methodological contrast (a threshold classifier, a reproducibility study, and two single-centre classifiers).

## A.4 Data extraction

Each included source was read in full (Nguyen 2021 as its bioRxiv preprint; the published article reportedly adds external validation and leave-one-site-out CV, not checked). Notes record page numbers, and the comparison matrix (`literature/papers.csv`) was filled from the notes, not from abstracts, with page numbers in brackets and "not reported" or "n/a" in place of empty cells. The 21 Dzialas rows were copied from the review's tables and were not re-checked against the original papers.

## A.5 Limitations of the search

- PubMed plus snowballing only; no Scopus, Web of Science or Embase.
- Forward snowballing used a citation-graph lookup and not a Google Scholar session, so counts may differ slightly from Scholar's.
- oatd.org refused automated access; thesis coverage came from institutional repositories and eTheses services.
- Screening was done by one or two people.
- Candidates on prodromal and early disease (identified in the 2026-11-29 searches) were not read in full, so the early-detection section of the survey covers only what the 17 sources contain.
