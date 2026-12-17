"""Add the missing dataset_description.json to each BIDS folder under data/raw.
Finds every folder that directly contains sub-* folders, writes the file only if it is
missing, and prints the BIDS root and the first subject labels of each dataset.
Raw images are not touched.

Run from the project folder:
    python scripts\31_add_bids_description.py
"""
import json
from pathlib import Path

RAW = Path("data/raw")

roots = sorted({p.parent for p in RAW.rglob("sub-*") if p.is_dir()})
if not roots:
    print("No sub-* folders found under data/raw")

for root in roots:
    subjects = sorted(p.name for p in root.iterdir() if p.is_dir() and p.name.startswith("sub-"))
    desc_file = root / "dataset_description.json"
    if desc_file.exists():
        status = "already exists"
    else:
        desc = {
            "Name": root.name,
            "BIDSVersion": "1.8.0",
            "DatasetType": "raw",
        }
        desc_file.write_text(json.dumps(desc, indent=2) + "\n", encoding="utf-8")
        status = "created"
    print(f"BIDS root: {root}")
    print(f"  dataset_description.json: {status}")
    print(f"  subjects: {len(subjects)}; first: {', '.join(subjects[:3])}")
