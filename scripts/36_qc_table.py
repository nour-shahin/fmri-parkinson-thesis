r"""Build the QC table (stage 3E) from the fMRIPrep confounds files.

One row per resting-state scan: dataset, subject, group, run, number of volumes, mean framewise
displacement (FD), share of high-motion volumes, volumes and seconds kept after scrubbing, and
whether the scan fails the numeric rules in docs/qc_rules.md. The visual verdict is filled in by
hand afterwards (column visual_verdict).

Limits (fixed in docs/qc_rules.md, do not change them here after seeing results):
    scrubbing limit per volume   FD > 0.5 mm
    mean FD limit per scan       > 0.3 mm excludes the scan
    minimum data kept            240 s after scrubbing

Writes:
    data/qc_table.csv        one row per scan (local, never committed)
    results/qc_summary.txt   aggregate numbers only, no subject IDs

Run from the project folder:
    python scripts\36_qc_table.py
    python scripts\36_qc_table.py E:\thesis-derivatives data\derivatives     (several output roots)
The pilot folder fmriprep-pilot is ignored; only fmriprep-neurocon and fmriprep-taowu are read.
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd
from scipy.stats import mannwhitneyu

SCRUB_FD = 0.5
MEAN_FD_LIMIT = 0.3
MIN_SECONDS = 240

RAW = Path("data/raw")
DEFAULT_TR = {"neurocon": 3.48, "taowu": 2.0}
NAME = re.compile(r"sub-(?P<sub>[A-Za-z0-9]+)_task-(?P<task>[A-Za-z0-9]+)(?:_run-(?P<run>\d+))?_desc-confounds")

roots = [Path(a) for a in sys.argv[1:]] or [Path("data/derivatives")]


def group_of(sub: str) -> str:
    if sub.startswith("patient"):
        return "PD"
    if sub.startswith("control"):
        return "HC"
    return "unknown"


def tr_of(ds: str, sub: str, task: str, run) -> tuple:
    stem = f"sub-{sub}_task-{task}" + (f"_run-{run}" if run else "") + "_bold.json"
    side = RAW / ds / ds / f"sub-{sub}" / "func" / stem
    try:
        return float(json.loads(side.read_text(encoding="utf-8"))["RepetitionTime"]), "sidecar"
    except Exception:
        return DEFAULT_TR[ds], "default"


rows = []
for root in roots:
    for ds in ("neurocon", "taowu"):
        folder = root / f"fmriprep-{ds}"
        if not folder.exists():
            continue
        for f in sorted(folder.rglob("*_desc-confounds_timeseries.tsv")):
            m = NAME.match(f.name)
            if not m:
                continue
            sub, task, run = m["sub"], m["task"], m["run"]
            fd = pd.read_csv(f, sep="\t", usecols=["framewise_displacement"])["framewise_displacement"].astype(float)
            tr, tr_src = tr_of(ds, sub, task, run)
            n_vol = len(fd)
            high = int((fd > SCRUB_FD).sum())
            kept = n_vol - high
            mean_fd = float(fd.mean())
            kept_sec = kept * tr
            fail_fd = mean_fd > MEAN_FD_LIMIT
            fail_data = kept_sec < MIN_SECONDS
            reasons = []
            if fail_fd:
                reasons.append(f"mean FD > {MEAN_FD_LIMIT} mm")
            if fail_data:
                reasons.append(f"< {MIN_SECONDS} s kept")
            rows.append({
                "dataset": ds, "subject": sub, "group": group_of(sub), "run": run or "1",
                "tr_s": tr, "tr_source": tr_src, "n_volumes": n_vol,
                "mean_fd_mm": round(mean_fd, 4), "high_motion_volumes": high,
                "high_motion_share": round(high / n_vol, 4), "volumes_kept": kept,
                "seconds_kept": round(kept_sec, 1),
                "excluded_by_numeric_rule": bool(reasons), "rule_reason": "; ".join(reasons),
                "visual_verdict": "",
            })

if not rows:
    sys.exit("No confounds files found. Check the output folders (fmriprep-neurocon, fmriprep-taowu).")

df = pd.DataFrame(rows).sort_values(["dataset", "subject", "run"])
Path("data").mkdir(exist_ok=True)
df.to_csv("data/qc_table.csv", index=False)

L = []
L.append(f"QC summary (numeric rules only; visual checks not included)")
L.append(f"Rules: scrub FD > {SCRUB_FD} mm; exclude scan if mean FD > {MEAN_FD_LIMIT} mm or < {MIN_SECONDS} s kept")
L.append(f"Scans in table: {len(df)}; subjects: {df.groupby(['dataset', 'subject']).ngroups}")
if (df["tr_source"] == "default").any():
    L.append(f"NOTE: TR taken from defaults for {(df['tr_source'] == 'default').sum()} scans (sidecar not found)")
L.append("")
L.append("Per site and group:")
for (ds, g), d in df.groupby(["dataset", "group"]):
    subj = d["subject"].nunique()
    q1, med, q3 = d["mean_fd_mm"].quantile([0.25, 0.5, 0.75])
    L.append(f"  {ds} {g}: {len(d)} scans, {subj} subjects; mean FD median {med:.3f} mm (IQR {q1:.3f} to {q3:.3f}); "
             f"high-motion share median {d['high_motion_share'].median():.3f}; "
             f"scans failing mean FD {int((d['mean_fd_mm'] > MEAN_FD_LIMIT).sum())}, "
             f"failing minimum data {int((d['seconds_kept'] < MIN_SECONDS).sum())}, "
             f"excluded by numeric rule {int(d['excluded_by_numeric_rule'].sum())}")

# subject level: a subject is kept if at least one scan passes the numeric rules
subj = df.groupby(["dataset", "subject", "group"]).agg(
    mean_fd=("mean_fd_mm", "mean"), any_pass=("excluded_by_numeric_rule", lambda x: not x.all())).reset_index()
L.append("")
L.append("Subjects with at least one scan passing the numeric rules (class balance after numeric rules):")
tot_pass = subj[subj["any_pass"]]
for ds, d in list(tot_pass.groupby("dataset")) + [("pooled", tot_pass)]:
    c = d["group"].value_counts()
    n = int(c.sum())
    maj = c.max() / n if n else float("nan")
    L.append(f"  {ds}: {n} subjects, " + ", ".join(f"{k} {v}" for k, v in c.items()) + f"; majority-class rate {maj:.3f}")
lost = subj[~subj["any_pass"]]
L.append(f"  Subjects with no passing scan: {len(lost)}")

L.append("")
L.append("Motion, PD versus HC within site (subject-level mean FD, Mann-Whitney U, two-sided):")
for ds, d in subj.groupby("dataset"):
    a = d[d["group"] == "PD"]["mean_fd"]
    b = d[d["group"] == "HC"]["mean_fd"]
    if len(a) >= 2 and len(b) >= 2:
        p = mannwhitneyu(a, b, alternative="two-sided").pvalue
        L.append(f"  {ds}: PD n={len(a)} median {a.median():.3f}; HC n={len(b)} median {b.median():.3f}; p = {p:.3f}")
    else:
        L.append(f"  {ds}: not enough subjects yet (PD {len(a)}, HC {len(b)})")

text = "\n".join(L)
print(text)
Path("results").mkdir(exist_ok=True)
Path("results/qc_summary.txt").write_text(text + "\n", encoding="utf-8")
print("\nWrote data/qc_table.csv (local) and results/qc_summary.txt (aggregate)")
