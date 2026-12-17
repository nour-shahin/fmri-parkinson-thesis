"""Convert numeric values stored as text in the JSON sidecars (for example "RepetitionTime": "3.48")
into numbers, because fMRIPrep requires numeric types. Values are not changed, only their type.

Before changing anything, the original sidecars are saved to data/sidecars_original.zip
(only if that file does not exist yet). Safe to run more than once.

Run from the project folder:
    python scripts\33_fix_sidecar_types.py
"""
import json
import zipfile
from pathlib import Path

RAW = Path("data/raw")
BACKUP = Path("data/sidecars_original.zip")
NUMERIC_KEYS = [
    "RepetitionTime", "EchoTime", "FlipAngle", "InversionTime", "SliceThickness",
    "SpacingBetweenSlices", "MagneticFieldStrength", "EffectiveEchoSpacing",
    "TotalReadoutTime", "DwellTime",
]

files = sorted(p for p in RAW.rglob("*.json") if p.name != "dataset_description.json")

if not BACKUP.exists():
    with zipfile.ZipFile(BACKUP, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, p.relative_to(RAW))
    print(f"Backup of {len(files)} sidecars written to {BACKUP}")
else:
    print(f"Backup already exists: {BACKUP} (not overwritten)")


def to_number(s: str):
    try:
        f = float(s)
    except ValueError:
        return None
    return int(f) if f.is_integer() and "." not in s else f


changed_files = 0
changed_values = {}
for p in files:
    try:
        meta = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        print(f"Skipped (not readable): {p}")
        continue
    modified = False
    for k in NUMERIC_KEYS:
        v = meta.get(k)
        if isinstance(v, str):
            num = to_number(v.strip())
            if num is not None:
                meta[k] = num
                modified = True
                changed_values[k] = changed_values.get(k, 0) + 1
    if modified:
        p.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        changed_files += 1

print(f"Sidecars checked: {len(files)}; files changed: {changed_files}")
for k, n in sorted(changed_values.items()):
    print(f"  {k}: {n} values converted to numbers")
