r"""Combine the IDA image list with the clinical tables (aggregate counts only).

The image export has only: Subject ID, Sex, Age, Description, Type (no visit, no group, no date). So the visit of each
image is found by matching its Age to the participant's AGE_AT_VISIT (closest visit, tolerance 0.35 years).
Then the script counts, per cohort: subjects with resting-state images, their first scan and visit, medication
treatment at that visit (PD), and, for prodromal participants, how many are later diagnosed with idiopathic PD
AFTER the first scan (usable labels for a prediction task) and how long they were followed.

Inputs (data/ppmi): imaging_search.csv and the tables under clinical/ (Participant_Status, Age_at_visit, curated cut).
No IDs or rows are printed. Output also in results/ppmi_pool_audit.txt.

Run from the project folder:
    python scripts\55_ppmi_pool_audit.py
"""
import re
from pathlib import Path

import pandas as pd

BASE = Path("data/ppmi/clinical")
IMG = Path("data/ppmi/imaging_search.csv")
TOL = 0.35
lines = []


def out(text=""):
    print(text)
    lines.append(text)


def show(obj, title):
    out(title)
    out(obj.to_string())
    out()


def find(pattern):
    hits = sorted(BASE.rglob(pattern))
    return hits[0] if hits else None


img = pd.read_csv(IMG)
img["PATNO"] = pd.to_numeric(img["Subject ID"], errors="coerce")
desc = img["Description"].astype(str).str.lower()
inc = desc.str.contains(r"rs[-_ ]?f?mri|resting|bold[_ ]?rs|rs[_ ]bold|bold_rest|mri_bold|fmri_ep2d_bold|\bbold\b", regex=True)
exc = desc.str.contains(r"\bnm\b|nm-|nm_|gre|dti|b0", regex=True)
img["rs"] = inc & ~exc
out(f"Images in the export: {len(img)}; flagged resting-state by description: {int(img['rs'].sum())}; "
    f"subjects with at least one: {img.loc[img['rs'], 'PATNO'].nunique()}")
show(img.loc[~img["rs"], "Description"].value_counts().head(8).rename("images"), "Descriptions not flagged (top 8; check)")

status = pd.read_csv(find("Participant_Status_*.csv"), usecols=["PATNO", "COHORT_DEFINITION"])
age = pd.read_csv(find("Age_at_visit_*.csv")).dropna(subset=["AGE_AT_VISIT"])
cut_f = find("PPMI_Curated_Data_Cut_Public_*.xlsx")
hdr = pd.read_excel(cut_f, sheet_name=0, nrows=0).columns.tolist()
cut = pd.read_excel(cut_f, sheet_name=0, usecols=[c for c in ["PATNO", "EVENT_ID", "YEAR", "PRIMDIAG", "PDTRTMNT"] if c in hdr])
cut["YEAR"] = pd.to_numeric(cut["YEAR"], errors="coerce")

rsi = img[img["rs"]].reset_index().rename(columns={"index": "img_idx"})
m = rsi.merge(age, on="PATNO", how="left")
m["diff"] = (m["Age"] - m["AGE_AT_VISIT"]).abs()
best = m.sort_values("diff").groupby("img_idx", as_index=False).first()
best["matched"] = best["diff"] <= TOL
out(f"Images matched to a visit by age (tolerance {TOL} y): {int(best['matched'].sum())} of {len(best)}")
out()
best = best.merge(status, on="PATNO", how="left")
best["COHORT_DEFINITION"] = best["COHORT_DEFINITION"].fillna("unknown")

subj = best.groupby("COHORT_DEFINITION")["PATNO"].nunique().rename("subjects with a resting-state image")
show(subj, "1. Subjects with resting-state images, per cohort")

first = best.sort_values("Age").groupby("PATNO", as_index=False).first()
fm = first[first["matched"]].merge(cut, on=["PATNO", "EVENT_ID"], how="left", suffixes=("", "_cut"))
show(pd.crosstab(fm["EVENT_ID"], fm["COHORT_DEFINITION"]).head(14), "2. First resting-state scan: matched visit (rows, first 14) by cohort (columns)")

fm["baseline"] = fm["EVENT_ID"].isin(["BL", "SC"]).map({True: "first scan at SC/BL", False: "first scan later"})
show(pd.crosstab(fm["baseline"], fm["COHORT_DEFINITION"]), "3. First scan at screening or baseline, per cohort")

pdm = fm[fm["COHORT_DEFINITION"] == "Parkinson's Disease"]
show(pd.crosstab(pdm["baseline"], pdm["PDTRTMNT"].astype(object).fillna("missing")),
     "4. PD participants: first scan timing (rows) by dopaminergic treatment at that visit, 0 = no, 1 = yes (columns)")

nvis = best[best["matched"]].groupby(["COHORT_DEFINITION", "PATNO"])["EVENT_ID"].nunique().rename("visits").reset_index()
show(nvis.groupby("COHORT_DEFINITION")["visits"].value_counts().sort_index().rename("subjects"),
     "5. Number of different visits with a resting-state image, per cohort")

pro = fm[fm["COHORT_DEFINITION"] == "Prodromal"].copy()
dx = cut[pd.to_numeric(cut["PRIMDIAG"], errors="coerce") == 1].groupby("PATNO")["YEAR"].min().rename("pd_year")
last = cut.groupby("PATNO")["YEAR"].max().rename("last_year")
pro = pro.merge(dx, on="PATNO", how="left").merge(last, on="PATNO", how="left")
t0 = pro["YEAR"]
conv = pro["pd_year"] > t0
already = pro["pd_year"] <= t0
follow = pro["last_year"] - t0
out("6. Prodromal participants (first scan matched to a visit): labels for a prediction task")
out(f"   participants: {len(pro)}")
out(f"   already diagnosed with PD at or before the first scan (excluded from prediction): {int(already.sum())}")
out(f"   later diagnosed with idiopathic PD AFTER the first scan (converters): {int(conv.sum())}")
if conv.any():
    tt = (pro.loc[conv, 'pd_year'] - t0[conv])
    out(f"   years from first scan to diagnosis: median {tt.median():.1f}, quartiles {tt.quantile(.25):.1f} to {tt.quantile(.75):.1f}")
nocv = pro["pd_year"].isna()
out(f"   no PD diagnosis recorded: {int(nocv.sum())}; of these followed at least 2 years after the scan: {int((nocv & (follow >= 2)).sum())}, at least 4 years: {int((nocv & (follow >= 4)).sum())}, shorter than 2 years: {int((nocv & (follow < 2)).sum())}")
out()

Path("results").mkdir(exist_ok=True)
Path("results/ppmi_pool_audit.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
out("Saved to results/ppmi_pool_audit.txt")
