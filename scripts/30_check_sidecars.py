"""Report which scan metadata exists in the JSON sidecars, per dataset and scan type.
Prints only aggregate information (no dates, no names).

Run from the project folder with the environment activated:
    python scripts\\30_check_sidecars.py
"""
import json
from collections import defaultdict
from pathlib import Path

RAW = Path("data/raw")
OUT = Path("results/sidecar_check.txt")
FIELDS = ["RepetitionTime", "SliceTiming", "PhaseEncodingDirection",
          "EchoTime", "FlipAngle", "MagneticFieldStrength", "SliceThickness"]


def dataset_of(path: Path) -> str:
    low = str(path).lower()
    if "neurocon" in low:
        return "NEUROCON"
    if "taowu" in low or "tao" in low:
        return "TaoWu"
    return "other"


def scan_type(path: Path) -> str:
    name = path.name.lower()
    if "bold" in name or "rest" in name:
        return "rest"
    if "t1w" in name:
        return "T1w"
    return "other"


stats = defaultdict(lambda: {"n": 0, "present": defaultdict(int), "values": defaultdict(set)})

for js in RAW.rglob("*.json"):
    try:
        meta = json.loads(js.read_text(encoding="utf-8"))
    except Exception:
        continue
    key = (dataset_of(js), scan_type(js))
    s = stats[key]
    s["n"] += 1
    for f in FIELDS:
        if f in meta:
            s["present"][f] += 1
            if f != "SliceTiming":
                s["values"][f].add(str(meta[f]))

lines = []
for (ds, st), s in sorted(stats.items()):
    lines.append(f"== {ds} / {st}: {s['n']} sidecars")
    for f in FIELDS:
        vals = sorted(s["values"][f])
        shown = ", ".join(vals[:5]) + (" ..." if len(vals) > 5 else "")
        lines.append(f"  {f}: present in {s['present'][f]}/{s['n']}"
                     + (f"  values: {shown}" if vals else ""))

text = "\n".join(lines) if lines else "No JSON sidecars found under data/raw"
print(text)
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(text + "\n", encoding="utf-8")
