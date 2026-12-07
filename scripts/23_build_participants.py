r"""Step 4: build data\participants.csv (one row per subject, both NITRC sets).

Run from the project root with the virtual environment active:
    python scripts\23_build_participants.py

Writes:
    data\participants.csv            local only (data\ is ignored by Git)
    results\participants_summary.txt aggregate numbers only, safe to commit
Birth dates and scan dates are NOT copied into the output.
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path("data") / "raw"
OUT = Path("data") / "participants.csv"
SUMMARY = Path("results") / "participants_summary.txt"
problems = []


def check(condition, message):
    if not condition:
        problems.append(message)


def table(name):
    return next((ROOT / name).rglob(f"{name}_patients.tsv"))


def build_row(dataset, sid, group, age, sex, hy, base):
    t1 = sorted(base.rglob(f"sub-{sid}_T1w.nii.gz"))
    bold = sorted(base.rglob(f"sub-{sid}_task-resting*_bold.nii.gz"))
    check(len(t1) == 1, f"{sid}: expected 1 T1w file, found {len(t1)}")
    check(len(bold) >= 1, f"{sid}: no resting-state bold file")
    prefix = "patient" if group == "PD" else "control"
    check(str(sid).startswith(prefix), f"{sid}: ID prefix does not match group {group}")
    return {
        "subject_id": f"sub-{sid}",
        "dataset": dataset,
        "group": group,
        "label": 1 if group == "PD" else 0,
        "age": age,
        "sex": sex,
        "hy": hy,
        "n_bold": len(bold),
        "t1_file": t1[0].relative_to(ROOT).as_posix() if t1 else "",
        "bold_files": ";".join(p.relative_to(ROOT).as_posix() for p in bold),
    }


rows = []

# ---- NEUROCON ----
nc = pd.read_csv(table("neurocon"), sep="\t")
for _, r in nc.iterrows():
    group = "PD" if r["status"] == "PD" else "HC"
    row = build_row("NEUROCON", r["code"], group, r["age"], r["sex"], r["H&Y"],
                    ROOT / "neurocon")
    row["updrs_motor_on"] = r["UPDRS_motor_ON"]
    row["updrs_motor_off"] = r["UPDRS_motor_OFF"]
    row["treatment_text"] = r["Treatment"]
    rows.append(row)

# ---- Tao Wu ----
tw = pd.read_csv(table("taowu"), sep="\t")
for _, r in tw.iterrows():
    group = "HC" if str(r["name"]).startswith("control") else "PD"
    row = build_row("TaoWu", r["name"], group, r["age"], r["sex"], r["H_Y"],
                    ROOT / "taowu")
    row["mmse"] = r["mmse"]
    row["disease_duration"] = r["disease_duration"]
    rows.append(row)

df = pd.DataFrame(rows)

# ---- sanity checks ----
check(df["subject_id"].is_unique, "duplicate subject IDs")
check(((df["group"] == "PD") == df["hy"].notna()).all(),
      "H&Y is not present exactly for the PD subjects")
counts = df.groupby(["dataset", "group"]).size().to_dict()
check(counts.get(("NEUROCON", "PD")) == 27 and counts.get(("NEUROCON", "HC")) == 16,
      f"NEUROCON counts differ from 27 PD / 16 HC: {counts}")
check(counts.get(("TaoWu", "PD")) == 20 and counts.get(("TaoWu", "HC")) == 20,
      f"Tao Wu counts differ from 20 PD / 20 HC: {counts}")

df.to_csv(OUT, index=False, encoding="utf-8")

# ---- aggregate summary (no per-subject data) ----
lines = [f"participants.csv: {len(df)} subjects, columns: {list(df.columns)}", ""]
for (ds, g), d in df.groupby(["dataset", "group"]):
    lines.append(
        f"{ds} {g}: subjects={len(d)}, scans={int(d['n_bold'].sum())}, "
        f"age={d['age'].mean():.2f}+-{d['age'].std():.2f}, "
        f"male={int((d['sex'] == 'M').sum())} ({(d['sex'] == 'M').mean() * 100:.0f}%)"
    )
lines.append("")
lines.append("PROBLEMS: " + ("none" if not problems else "; ".join(problems)))
text = "\n".join(lines)
print(text)
SUMMARY.parent.mkdir(exist_ok=True)
SUMMARY.write_text(text, encoding="utf-8")
sys.exit(1 if problems else 0)
