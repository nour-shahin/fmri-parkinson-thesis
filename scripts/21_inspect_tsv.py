r"""Step 4b: look inside the clinical tables and count scans per subject.

Run from the project root with the virtual environment active:
    python scripts\21_inspect_tsv.py
Writes results\tsv_inspection.txt as well as printing it.
"""
import re
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path("data") / "raw"
SETS = {"neurocon": "neurocon_patients.tsv", "taowu": "taowu_patients.tsv"}
lines = []


def log(text=""):
    print(text)
    lines.append(str(text))


pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 50)

for name, tsv_name in SETS.items():
    base = ROOT / name
    log(f"=== {name} ===")
    tsv_files = list(base.rglob(tsv_name))
    if not tsv_files:
        log(f"  {tsv_name} not found")
        continue
    df = pd.read_csv(tsv_files[0], sep="\t")
    log(f"  table: {tsv_files[0].relative_to(ROOT)}")
    log(f"  rows: {len(df)}, columns: {list(df.columns)}")
    log(df.head(8).to_string())
    for col in df.columns:
        if df[col].nunique() <= 6:
            log(f"  value counts for '{col}': {df[col].value_counts(dropna=False).to_dict()}")

    bold = [p for p in base.rglob("*_bold.nii.gz")]
    per_subject = Counter(
        m.group(0) for p in bold if (m := re.search(r"sub-[A-Za-z0-9]+", str(p)))
    )
    log(f"  subjects with bold scans: {len(per_subject)}")
    log(f"  bold scans per subject (scans: how many subjects): {dict(Counter(per_subject.values()))}")
    log(f"  example subject IDs: {sorted(per_subject)[:6]} ... {sorted(per_subject)[-3:]}")
    log(f"  example bold file names: {[p.name for p in bold[:3]]}")
    log()

Path("results").mkdir(exist_ok=True)
Path("results/tsv_inspection.txt").write_text("\n".join(lines), encoding="utf-8")
