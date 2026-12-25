r"""Second PPMI audit (aggregate counts only): code meanings and who changes diagnosis over time.

Reads the curated data cut (data/ppmi/clinical/PPMI_Curated_Data_Cut_Public_*.xlsx) and the MRI
acquisition table. Prints:
  1. The meaning of the codes of key variables (from the data dictionary sheet; metadata only).
  2. For participants with a resting-state session: follow-up length and, among participants who were
     in the prodromal cohort and not yet diagnosed with PD at baseline, how many later receive the
     primary diagnosis 'Idiopathic PD' (PRIMDIAG code 1) in the curated cut.
  3. The same follow-up counts for PD and healthy participants (visits per person).
It prints no IDs and no rows. Output is also saved to results/ppmi_audit2.txt.

Run from the project folder:
    python scripts\52_ppmi_conversion_audit.py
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


def show(obj, title):
    out(title)
    out(obj.to_string())
    out()


cut_f = find("PPMI_Curated_Data_Cut_Public_*.xlsx")
mri_f = find("Xing_Core_Lab_-_MRI_acquisition_metadata_*.csv")
status_f = find("Participant_Status_*.csv")
if not (cut_f and mri_f and status_f):
    raise SystemExit("Curated cut, MRI acquisition table and participant status are required.")

# 1. code meanings
dd = pd.read_excel(cut_f, sheet_name="Data dictionary")
dd["Variable"] = dd["Variable"].ffill()
for v in ["COHORT", "PRIMDIAG", "NSD_Status", "NSD_STAGE", "Clinical_Stage", "PDTRTMNT", "analytic_subgroup"]:
    sub = dd[dd["Variable"] == v][["Code", "Decode"]].fillna("")
    if len(sub):
        show(sub.reset_index(drop=True), f"1. Code meanings: {v}")

# 2. follow-up and conversions
hdr = pd.read_excel(cut_f, sheet_name=0, nrows=0).columns.tolist()
want = [c for c in ["PATNO", "EVENT_ID", "COHORT", "YEAR", "PRIMDIAG", "NSD_STAGE", "Clinical_Stage", "PDTRTMNT"] if c in hdr]
cut = pd.read_excel(cut_f, sheet_name=0, usecols=want)
mri = pd.read_csv(mri_f)
rs_ids = set(mri[mri["MRI_SEQ_RS"].map(yes)]["PATNO"])
status = pd.read_csv(status_f, usecols=["PATNO", "COHORT_DEFINITION"])
cut = cut[cut["PATNO"].isin(rs_ids)].merge(status, on="PATNO", how="left")
cut["YEAR"] = pd.to_numeric(cut.get("YEAR"), errors="coerce")
out(f"2. Visit rows in the curated cut for participants with a resting-state session: {len(cut)} "
    f"({cut['PATNO'].nunique()} participants)")
if cut["YEAR"].notna().any():
    show(cut.groupby("EVENT_ID")["YEAR"].agg(["count", "mean"]).round(2).head(15),
         "   YEAR by visit (to check what YEAR means; first 15 visits)")

vis = cut.groupby(["COHORT_DEFINITION", "PATNO"]).agg(
    n_visits=("EVENT_ID", "nunique"),
    span_years=("YEAR", lambda s: (s.max() - s.min()) if s.notna().any() else float("nan")),
).reset_index()
show(vis.groupby("COHORT_DEFINITION")[["n_visits", "span_years"]].describe().round(1).T,
     "3. Visits per participant and follow-up span in years, per cohort")

pro = cut[cut["COHORT_DEFINITION"] == "Prodromal"].copy()
if "PRIMDIAG" in pro:
    pro["pd_dx"] = pd.to_numeric(pro["PRIMDIAG"], errors="coerce") == 1
    bl = pro[pro["EVENT_ID"] == "BL"].groupby("PATNO")["pd_dx"].max()
    not_pd_bl = set(bl[~bl].index) | (set(pro["PATNO"]) - set(bl.index))
    later = pro[pro["PATNO"].isin(not_pd_bl) & (pro["EVENT_ID"] != "BL")]
    conv = later.groupby("PATNO")["pd_dx"].max()
    out("4. Prodromal participants with a resting-state session and no PD diagnosis at baseline")
    out(f"   participants: {len(not_pd_bl)}")
    out(f"   with at least one later visit in the curated cut: {later['PATNO'].nunique()}")
    out(f"   later diagnosed 'Idiopathic PD' (PRIMDIAG = 1): {int(conv.sum())}")
    if conv.sum() > 0 and pro["YEAR"].notna().any():
        t = []
        for p in conv[conv].index:
            r = pro[pro["PATNO"] == p].sort_values("YEAR")
            y0 = r["YEAR"].min()
            y1 = r[r["pd_dx"]]["YEAR"].min()
            t.append(y1 - y0)
        s = pd.Series(t, dtype=float)
        out(f"   time from first row to first PD diagnosis (years): median {s.median():.1f}, min {s.min():.1f}, max {s.max():.1f}")
    out()
if "NSD_STAGE" in pro:
    first = pro.sort_values("EVENT_ID").groupby("PATNO").first()
    show(first["NSD_STAGE"].astype(object).fillna("missing").value_counts().rename("participants"),
         "5. NSD stage (first row of each prodromal participant with resting-state data)")

Path("results").mkdir(exist_ok=True)
Path("results/ppmi_audit2.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
out("Saved to results/ppmi_audit2.txt")
