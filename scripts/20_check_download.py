"""Step 4 check: summarise the downloaded NITRC datasets (NEUROCON, Tao Wu).

Run from the project root with the virtual environment active:
    python scripts\20_check_download.py
Writes results\download_check.txt as well as printing it.
"""
import json
import re
from pathlib import Path

ROOT = Path("data") / "raw"
SETS = ["neurocon", "taowu"]
lines = []


def log(text=""):
    print(text)
    lines.append(text)


for name in SETS:
    base = ROOT / name
    log(f"=== {name} ({base}) ===")
    if not base.exists():
        log("  folder not found - extract the archive first")
        continue
    files = [p for p in base.rglob("*") if p.is_file()]
    subjects = sorted({m.group(0) for p in files
                       if (m := re.search(r"sub-[A-Za-z0-9]+", str(p)))})
    bold = [p for p in files if p.name.endswith("_bold.nii.gz")]
    t1 = [p for p in files if p.name.endswith("_T1w.nii.gz")]
    tables = [p for p in files if p.suffix in (".tsv", ".csv", ".xlsx", ".txt")]
    log(f"  files total: {len(files)}")
    log(f"  subjects (sub-*): {len(subjects)}")
    log(f"  resting-state bold files: {len(bold)}")
    log(f"  T1w files: {len(t1)}")
    log(f"  table-like files (clinical data?): {[str(p.relative_to(base)) for p in tables]}")
    trs = {}
    for p in bold + t1:
        js = p.with_suffix("").with_suffix(".json")
        if js.exists():
            kind = "bold" if p in bold else "T1w"
            tr = json.loads(js.read_text(encoding="utf-8")).get("RepetitionTime")
            trs.setdefault(kind, set()).add(tr)
    log(f"  RepetitionTime values in sidecars: { {k: sorted(map(str, v)) for k, v in trs.items()} }")
    log()

Path("results").mkdir(exist_ok=True)
Path("results/download_check.txt").write_text("\n".join(lines), encoding="utf-8")
