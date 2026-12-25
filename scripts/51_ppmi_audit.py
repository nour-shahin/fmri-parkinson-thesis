r"""First audit of PPMI resting-state fMRI availability (aggregate counts only).

Uses these tables from data/ppmi/clinical (found by name, any sub-folder):
    Participant_Status_*.csv                        cohort of each participant
    Xing_Core_Lab_-_MRI_acquisition_metadata_*.csv  which visits have a resting-state sequence (MRI_SEQ_RS)
    Age_at_visit_*.csv, Demographics_*.csv          age and sex

It prints only counts and summary numbers, never participant IDs or rows, so the output can be
pasted into the chat. It is also saved to results/ppmi_audit.txt.

Run from the project folder:
    python scripts\51_ppmi_audit.py
"""
from pathlib import Path

import pandas as pd

BASE = Path("data/ppmi/clinical")
lines = []


def out(text=""):
    print(text)
    lines.append(text)


def find(pattern):
    hits = sorted(BASE.rglob(pattern))
    return hits[0] if hits else None


def truthy(v):
    return str(v).strip().lower() in {"1", "1.0", "yes", "y", "true", "t"}


def show(series_or_df, title):
    out(title)
    out(series_or_df.to_string())
    out()


status_f = find("Participant_Status_*.csv")
mri_f = find("Xing_Core_Lab_-_MRI_acquisition_metadata_*.csv")
age_f = find("Age_at_visit_*.csv")
demo_f = find("Demographics_*.csv")
for name, f in [("participant status", status_f), ("MRI acquisition metadata", mri_f),
                ("age at visit", age_f), ("demographics", demo_f)]:
    out(f"{name}: {'found' if f else 'NOT FOUND'}")
out()
if not (status_f and mri_f):
    raise SystemExit("Participant status and MRI acquisition metadata are required.")

status = pd.read_csv(status_f, usecols=lambda c: c in {"PATNO", "COHORT", "COHORT_DEFINITION", "ENROLL_STATUS"})
mri = pd.read_csv(mri_f)

show(status.groupby(["COHORT", "COHORT_DEFINITION"], dropna=False).size().rename("participants"),
     "1. Participants per cohort (all PPMI, with or without imaging)")
if "ENROLL_STATUS" in status:
    show(status["ENROLL_STATUS"].value_counts(dropna=False), "   Enrollment status values")

out("2. Resting-state sequence flags in the MRI acquisition table")
for col in ["MRI_SEQ_RS", "MRI_IMAGE_ACCEPTABLE", "PREVIOUSLY_ACQUIRED"]:
    if col in mri:
        show(mri[col].value_counts(dropna=False), f"   {col} values (rows)")
out(f"   MRI sessions in table: {len(mri)}; participants: {mri['PATNO'].nunique()}")
out()

rs = mri[mri["MRI_SEQ_RS"].map(truthy)].copy()
rs_ok = rs[rs["MRI_IMAGE_ACCEPTABLE"].map(truthy)] if "MRI_IMAGE_ACCEPTABLE" in rs else rs
out(f"3. Sessions with a resting-state sequence: {len(rs)}; of these flagged acceptable: {len(rs_ok)}")
out(f"   Participants with at least one such session: {rs['PATNO'].nunique()} (acceptable: {rs_ok['PATNO'].nunique()})")
out()

rsm = rs_ok.merge(status, on="PATNO", how="left")
show(rsm.groupby("COHORT_DEFINITION", dropna=False)["PATNO"].nunique().rename("participants with acceptable rs-fMRI"),
     "4. Participants with acceptable resting-state scans, per cohort")
show(pd.crosstab(rsm["EVENT_ID"], rsm["COHORT_DEFINITION"].fillna("unknown")),
     "5. Resting-state sessions per visit (rows) and cohort (columns)")

per_p = rsm.groupby(["COHORT_DEFINITION", "PATNO"], dropna=False).size().rename("n").reset_index()
show(per_p.groupby("COHORT_DEFINITION", dropna=False)["n"].value_counts().sort_index().rename("participants"),
     "6. Participants by number of resting-state sessions (longitudinal data), per cohort")

if "MRI_SCAN_DATE" in rsm:
    rsm["_d"] = pd.to_datetime(rsm["MRI_SCAN_DATE"], errors="coerce")
    first = rsm.sort_values("_d").groupby("PATNO", as_index=False).first()
else:
    first = rsm.groupby("PATNO", as_index=False).first()
show(pd.crosstab(first["EVENT_ID"], first["COHORT_DEFINITION"].fillna("unknown")),
     "7. First resting-state visit per participant (rows) by cohort (columns)")

if age_f:
    age = pd.read_csv(age_f)
    fa = first.merge(age, on=["PATNO", "EVENT_ID"], how="left")
    g = fa.groupby("COHORT_DEFINITION", dropna=False)["AGE_AT_VISIT"].agg(["count", "mean", "std", "min", "max"]).round(1)
    show(g, "8. Age at the first resting-state visit, per cohort")
if demo_f:
    demo = pd.read_csv(demo_f, usecols=lambda c: c in {"PATNO", "SEX"})
    demo = demo.dropna(subset=["SEX"]).groupby("PATNO", as_index=False).first()
    fs = first.merge(demo, on="PATNO", how="left")
    show(pd.crosstab(fs["COHORT_DEFINITION"].fillna("unknown"), fs["SEX"].fillna("missing")),
         "9. Sex codes (columns) per cohort (rows), first resting-state visit")

if "PROTOCOL" in rsm:
    show(rsm["PROTOCOL"].value_counts(dropna=False).head(10), "10. Protocol values among resting-state sessions (top 10)")

Path("results").mkdir(exist_ok=True)
Path("results/ppmi_audit.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
out("Saved to results/ppmi_audit.txt")
