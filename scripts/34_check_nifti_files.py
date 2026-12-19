"""Check that every *.nii.gz under data/raw is really gzip-compressed.

fMRIPrep stops with "is not a gzip file" when a file named .nii.gz is something else
(for example an uncompressed NIfTI with a wrong name). This script classifies each file
by its first bytes:
    gzip         starts with 1f 8b                      (correct)
    plain NIfTI  header size field 348 (little or big endian)  (wrong name, can be fixed)
    other        anything else                          (damaged or not an image: re-download)

Run from the project folder:
    python scripts\34_check_nifti_files.py           (report only)
    python scripts\34_check_nifti_files.py --fix     (compress plain NIfTI files in place)

--fix only touches files classified as plain NIfTI: the content is compressed with gzip and
the file keeps its name. The image data are unchanged.
"""
import gzip
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAW = Path("data/raw")
FIX = "--fix" in sys.argv


def classify(path: Path) -> str:
    with path.open("rb") as f:
        head = f.read(4)
    if head[:2] == b"\x1f\x8b":
        return "gzip"
    if head in (b"\x5c\x01\x00\x00", b"\x00\x00\x01\x5c"):
        return "plain NIfTI"
    return "other"


def dataset_of(path: Path) -> str:
    low = str(path).lower()
    return "NEUROCON" if "neurocon" in low else "TaoWu" if "taowu" in low else "other"


files = sorted(RAW.rglob("*.nii.gz"))
counts = defaultdict(Counter)
bad = []
for p in files:
    kind = classify(p)
    counts[dataset_of(p)][kind] += 1
    if kind != "gzip":
        bad.append((p, kind))

print(f"Files checked: {len(files)}")
for ds, c in sorted(counts.items()):
    print(f"  {ds}: " + ", ".join(f"{k} {v}" for k, v in sorted(c.items())))

if bad:
    print(f"\nNot gzip: {len(bad)} files; first 15:")
    for p, kind in bad[:15]:
        print(f"  [{kind}] {p.relative_to(RAW)}  ({p.stat().st_size} bytes)")

if FIX:
    fixed = 0
    for p, kind in bad:
        if kind != "plain NIfTI":
            continue
        tmp = p.with_name(p.name + ".tmp")
        with p.open("rb") as src, gzip.open(tmp, "wb") as dst:
            shutil.copyfileobj(src, dst)
        tmp.replace(p)
        fixed += 1
    print(f"\nCompressed {fixed} plain NIfTI files in place.")
elif any(k == "plain NIfTI" for _, k in bad):
    print("\nRun again with --fix to compress the plain NIfTI files.")
