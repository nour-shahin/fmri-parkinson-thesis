r"""Step 4c: group-level clinical summary of the two NITRC sets.

Run from the project root with the virtual environment active:
    python scripts\22_clinical_summary.py
Writes results\clinical_summary.txt as well as printing it.
Birth dates and scan dates are never printed.
"""
from pathlib import Path

import pandas as pd

ROOT = Path("data") / "raw"
lines = []


def log(text=""):
    print(text)
    lines.append(str(text))


def ms(series):
    s = pd.to_numeric(series, errors="coerce").dropna()
    if s.empty:
        return "n=0"
    return f"n={len(s)}, mean={s.mean():.2f}, sd={s.std():.2f}, min={s.min():g}, max={s.max():g}"


def find(name):
    return next((ROOT / name).rglob(f"{name}_patients.tsv"))


# ---------------- NEUROCON ----------------
nc = pd.read_csv(find("neurocon"), sep="\t")
nc["group"] = nc["status"].map({"PD": "PD", "NORMAL": "HC"})
bold = list((ROOT / "neurocon").rglob("*_bold.nii.gz"))
scans = pd.Series([p.name.split("_")[0].replace("sub-", "") for p in bold]).value_counts()
nc["n_bold"] = nc["code"].map(scans).fillna(0).astype(int)

log("=== NEUROCON ===")
for g, d in nc.groupby("group"):
    log(f"[{g}] subjects={len(d)}, bold scans={d['n_bold'].sum()}")
    log(f"  age: {ms(d['age'])}")
    log(f"  sex: {d['sex'].value_counts().to_dict()}")
    log(f"  subjects with only 1 scan: {d.loc[d['n_bold'] == 1, 'code'].tolist()}")
pd_ = nc[nc["group"] == "PD"]
log("[PD only]")
log(f"  H&Y: {ms(pd_['H&Y'])}")
log(f"  UPDRS_motor_ON : {ms(pd_['UPDRS_motor_ON'])}")
log(f"  UPDRS_motor_OFF: {ms(pd_['UPDRS_motor_OFF'])}")
log(f"  Treatment values: {pd_['Treatment'].value_counts(dropna=False).to_dict()}")
log(f"  columns present: {list(nc.columns)}")
log()

# ---------------- Tao Wu ----------------
tw = pd.read_csv(find("taowu"), sep="\t")
tw["group"] = tw["name"].str.startswith("control").map({True: "HC", False: "PD"})
log("=== Tao Wu ===")
for g, d in tw.groupby("group"):
    log(f"[{g}] subjects={len(d)}")
    log(f"  age: {ms(d['age'])}")
    log(f"  sex: {d['sex'].value_counts().to_dict()}")
    log(f"  MMSE: {ms(d['mmse'])}")
pd2 = tw[tw["group"] == "PD"]
log("[PD only]")
log(f"  H_Y: {ms(pd2['H_Y'])}")
log(f"  disease_duration: {ms(pd2['disease_duration'])}")
log(f"  columns present (no medication column?): {list(tw.columns)}")

Path("results").mkdir(exist_ok=True)
Path("results/clinical_summary.txt").write_text("\n".join(lines), encoding="utf-8")
