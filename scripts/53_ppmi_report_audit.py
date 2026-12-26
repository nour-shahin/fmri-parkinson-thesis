r"""Audit of the PPMI 2019 resting-state data report spreadsheet (aggregate counts only).

Reads data/ppmi/clinical/**/PPMI_fs-fMRI_dataReport_spreadsheet_*.xlsx (sheet 1 = scans, sheet 'Dictionary').
Prints: meaning of the key columns (metadata), scans and participants per cohort, visit categories,
medication usage, number of volumes, and head motion (mean framewise displacement) per cohort, including how
many scans would pass a mean FD limit of 0.3 mm (the limit in docs/qc_rules.md). No IDs, no rows.
Saved to results/ppmi_report_audit.txt.

Run from the project folder:
    python scripts\53_ppmi_report_audit.py          (mean FD limit 0.3 mm)
    python scripts\53_ppmi_report_audit.py 0.5      (any other limit, in mm)
"""
import sys
from pathlib import Path

import pandas as pd

BASE = Path("data/ppmi/clinical")
LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3   # mean FD limit in mm; try: python scripts\\53_ppmi_report_audit.py 0.5
lines = []


def out(text=""):
    print(text)
    lines.append(text)


def show(obj, title):
    out(title)
    out(obj.to_string())
    out()


hits = sorted(BASE.rglob("PPMI_fs-fMRI_dataReport_spreadsheet_*.xlsx")) or sorted(BASE.rglob("*dataReport*.xlsx"))
hits = [h for h in hits if not h.name.startswith("._")]
if not hits:
    raise SystemExit("Report spreadsheet not found under data/ppmi/clinical")
f = hits[0]
df = pd.read_excel(f, sheet_name=0)
out(f"Scans (rows): {len(df)}; participants: {df['PATNO'].nunique()}")
out()

try:
    dd = pd.read_excel(f, sheet_name="Dictionary")
    dd["Column name"] = dd["Column name"].ffill()
    keep = dd[dd["Column name"].isin(["Cohort", "VisitCategory", "MonthsSinceBL", "MedUsage", "HoursElapsed",
                                      "TotalVolumes", "MeanFD", "MaxFD", "MeanGS"])]
    show(keep[["Column name", "Definition", "Code", "Decode"]].fillna("").reset_index(drop=True),
         "1. Dictionary entries (metadata only)")
except Exception as e:
    out(f"1. Dictionary sheet not read ({type(e).__name__})")

coh = df["Cohort"].astype(str)
show(df.groupby(coh)["PATNO"].agg(scans="size", participants="nunique"), "2. Scans and participants per cohort")
if "VisitCategory" in df:
    show(pd.crosstab(df["VisitCategory"].astype(str), coh), "3. Scans per visit category (rows) and cohort (columns)")
if "MedUsage" in df:
    show(pd.crosstab(df["MedUsage"].astype(str), coh), "4. Medication usage (rows) by cohort (columns), scans")
if "TotalVolumes" in df:
    show(df["TotalVolumes"].value_counts().head(8).rename("scans"), "5. Number of volumes per scan (top values)")
if "MeanFD" in df:
    show(df.groupby(coh)["MeanFD"].describe().round(3), "6. Mean framewise displacement (mm) per cohort")
    ok = df["MeanFD"] <= LIMIT
    show(pd.crosstab(ok.map({True: f"MeanFD <= {LIMIT}", False: f"MeanFD > {LIMIT}"}), coh),
         f"7. Scans passing the mean FD limit of {LIMIT} mm (rows) by cohort (columns)")
    first = df.sort_values("MonthsSinceBL").groupby("PATNO", as_index=False).first() if "MonthsSinceBL" in df else df.groupby("PATNO", as_index=False).first()
    fc = first["Cohort"].astype(str)
    show(pd.crosstab((first["MeanFD"] <= LIMIT).map({True: "pass", False: "fail"}), fc),
         "8. Participants whose FIRST scan passes the limit (rows) by cohort (columns)")
    if "MedUsage" in first:
        show(pd.crosstab([fc, first["MedUsage"].astype(str)], (first["MeanFD"] <= LIMIT).map({True: "pass", False: "fail"})),
             "9. First scan: cohort and medication usage (rows) by mean FD pass or fail (columns)")

Path("results").mkdir(exist_ok=True)
Path("results/ppmi_report_audit.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
out("Saved to results/ppmi_report_audit.txt")
