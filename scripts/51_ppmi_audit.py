r"""Audit of PPMI resting-state fMRI availability (aggregate counts only), version 2.

Uses these tables from data/ppmi/clinical (found by name, any sub-folder):
    Participant_Status_*.csv                        cohort of each participant
    Xing_Core_Lab_-_MRI_acquisition_metadata_*.csv  which visits have a resting-state sequence (MRI_SEQ_RS)
    Age_at_visit_*.csv, Demographics_*.csv          age and sex
    PPMI_Curated_Data_Cut_Public_*.xlsx             subgroup, stage, treatment (optional, read if openpyxl is installed)

Changes against version 1: scans are NOT dropped when the 'acceptable' flag is empty (it is empty for
many sessions, which does not mean the scan is bad); the flag is shown as a separate breakdown.

It prints only counts and summary numbers, never participant IDs or rows, so the output can be pasted
into the chat. It is also saved to results/ppmi_audit.txt.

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


def yes(v):
    return str(v).strip().lower() in {"1", "1.0", "yes", "y", "true", "t"}


def flag(v):
    if pd.isna(v):
        return "missing"
    return "Yes" if yes(v) else "No"


def show(obj, title):
    out(title)
    out(obj.to_string())
    out()


status_f = find("Participant_Status_*.csv")
mri_f = find("Xing_Core_Lab_-_MRI_acquisition_metadata_*.csv")
age_f = find("Age_at_visit_*.csv")
demo_f = find("Demographics_*.csv")
cut_f = find("PPMI_Curated_Data_Cut_Public_*.xlsx")
if not (status_f and mri_f):
    raise SystemExit("Participant status and MRI acquisition metadata are required.")

status = pd.read_csv(status_f, usecols=lambda c: c in {"PATNO", "COHORT", "COHORT_DEFINITION"})
mri = pd.read_csv(mri_f)

out("A. Resting-state sessions (any session with MRI_SEQ_RS = Yes, regardless of the acceptable flag)")
rs = mri[mri["MRI_SEQ_RS"].map(yes)].copy()
rs["accept"] = rs["MRI_IMAGE_ACCEPTABLE"].map(flag) if "MRI_IMAGE_ACCEPTABLE" in rs else "missing"
out(f"   sessions: {len(rs)}; participants: {rs['PATNO'].nunique()}")
show(rs["accept"].value_counts(dropna=False).rename("sessions"), "   Acceptable flag among these sessions")
if "PROTOCOL" in rs:
    show(rs.groupby(["PROTOCOL", "accept"]).size().rename("sessions"), "   Protocol and acceptable flag")

rsm = rs.merge(status, on="PATNO", how="left")
rsm["COHORT_DEFINITION"] = rsm["COHORT_DEFINITION"].fillna("unknown")

best = rsm.groupby(["COHORT_DEFINITION", "PATNO"])["accept"].agg(
    lambda s: "has Yes" if (s == "Yes").any() else ("only missing" if (s == "missing").any() else "only No")).reset_index()
show(pd.crosstab(best["COHORT_DEFINITION"], best["accept"], margins=True),
     "B. Participants per cohort with any resting-state session, by best acceptable flag")

show(pd.crosstab(rsm["EVENT_ID"], rsm["COHORT_DEFINITION"]), "C. Resting-state sessions per visit (rows) and cohort (columns)")

if "MRI_SCAN_DATE" in rsm:
    rsm["_d"] = pd.to_datetime(rsm["MRI_SCAN_DATE"], errors="coerce", format="mixed")
    first = rsm.sort_values("_d").groupby("PATNO", as_index=False).first()
else:
    first = rsm.groupby("PATNO", as_index=False).first()
show(pd.crosstab(first["EVENT_ID"], first["COHORT_DEFINITION"]),
     "D. First resting-state visit per participant (rows) by cohort (columns)")

per_p = rsm.groupby(["COHORT_DEFINITION", "PATNO"]).size().rename("n").reset_index()
show(per_p.groupby("COHORT_DEFINITION")["n"].value_counts().sort_index().rename("participants"),
     "E. Participants by number of resting-state sessions, per cohort")

if age_f:
    fa = first.merge(pd.read_csv(age_f), on=["PATNO", "EVENT_ID"], how="left")
    show(fa.groupby("COHORT_DEFINITION")["AGE_AT_VISIT"].agg(["count", "mean", "std", "min", "max"]).round(1),
         "F. Age at the first resting-state visit, per cohort")
if demo_f:
    demo = pd.read_csv(demo_f, usecols=lambda c: c in {"PATNO", "SEX"}).dropna(subset=["SEX"]).groupby("PATNO", as_index=False).first()
    fs = first.merge(demo, on="PATNO", how="left")
    show(pd.crosstab(fs["COHORT_DEFINITION"], fs["SEX"].fillna("missing")), "G. Sex codes per cohort, first resting-state visit")

if cut_f:
    out("H. Curated data cut: baseline-visit categories among participants with a resting-state session")
    try:
        hdr = pd.read_excel(cut_f, sheet_name=0, nrows=0).columns.tolist()
        want = ["PATNO", "EVENT_ID", "subgroup", "analytic_subgroup", "NSD_Status", "NSD_STAGE", "Clinical_Stage",
                "PRIMDIAG", "PDTRTMNT", "duration_yrs"]
        cut = pd.read_excel(cut_f, sheet_name=0, usecols=[c for c in want if c in hdr])
        out(f"   columns read: {', '.join(c for c in want if c in hdr)}")
        out(f"   missing columns: {', '.join(c for c in want if c not in hdr) or 'none'}")
        ids = set(rs["PATNO"])
        base = cut[(cut["EVENT_ID"] == "BL") & (cut["PATNO"].isin(ids))].merge(status[["PATNO", "COHORT_DEFINITION"]], on="PATNO", how="left")
        out(f"   baseline rows among participants with a resting-state session: {len(base)}")
        for c in ["subgroup", "analytic_subgroup", "NSD_Status", "NSD_STAGE", "Clinical_Stage", "PRIMDIAG", "PDTRTMNT"]:
            if c in base:
                show(pd.crosstab(base[c].fillna("missing"), base["COHORT_DEFINITION"].fillna("unknown")), f"   {c} (rows) by cohort (columns)")
        if "duration_yrs" in base:
            d = base.groupby("COHORT_DEFINITION")["duration_yrs"].describe().round(2)
            show(d, "   Disease duration in years at baseline (curated cut), per cohort")
        dd = pd.read_excel(cut_f, sheet_name="Data dictionary")
        dd = dd[dd["Variable"].isin(want)][["Variable", "Description", "Code", "Decode"]]
        show(dd.fillna(""), "   Data dictionary entries for these variables (metadata only)")
    except Exception as e:
        out(f"   could not read the curated cut: {type(e).__name__}: {e}")
else:
    out("H. Curated data cut not found or not readable.")

Path("results").mkdir(exist_ok=True)
Path("results/ppmi_audit.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
out("Saved to results/ppmi_audit.txt")
