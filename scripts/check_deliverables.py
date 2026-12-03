"""Check the literature deliverables before upload.

Run from the repo root:  python scripts/check_deliverables.py
Checks:
  1. every bib key has a row in literature/papers.csv, and the reverse
  2. papers.csv has no empty cells
  3. every bib key has a note and a PDF (paths below; edit if yours differ)
  4. every [@key, p. N] citation in literature/survey_draft.md points to a key in the bib,
     and the page N appears in that key's papers.csv row
"""
import csv
import re
import sys
from pathlib import Path

LIT = Path("literature")
NOTES = LIT / "notes"      # expects literature/notes/<citekey>.md
PDFS = LIT / "pdfs"        # expects literature/pdfs/<citekey>.pdf  (edit if different)

bib_keys = re.findall(r"@\w+\{([^,]+),", (LIT / "references.bib").read_text(encoding="utf8"))
rows = list(csv.DictReader((LIT / "papers.csv").open(encoding="utf8")))
csv_keys = [r["citekey"] for r in rows]
problems = []

for k in set(bib_keys) - set(csv_keys):
    problems.append(f"bib key without papers.csv row: {k}")
for k in set(csv_keys) - set(bib_keys):
    problems.append(f"papers.csv row without bib entry: {k}")

for r in rows:
    for col, val in r.items():
        if not val.strip():
            problems.append(f"empty cell: {r['citekey']} / {col}")

for k in bib_keys:
    if not (NOTES / f"{k}.md").exists():
        problems.append(f"no note found: {NOTES / (k + '.md')}")
    if not (PDFS / f"{k}.pdf").exists():
        problems.append(f"no PDF found: {PDFS / (k + '.pdf')}")

survey = (LIT / "survey_draft.md").read_text(encoding="utf8")
survey = re.sub(r"`[^`]*`", "", survey)  # ignore inline code, e.g. the [@citekey, p. N] format example
row_text = {r["citekey"]: " ".join(r.values()) for r in rows}


def pages_in(text):
    pages = set()
    for a, b in re.findall(r"pp?\.\s*(\d+)(?:\s*[-\u2013]\s*(\d+))?", text):
        pages.update(range(int(a), int(b or a) + 1))
    # lists such as "pp. 4, 7"
    for m in re.finditer(r"pp\.\s*((?:\d+(?:[-\u2013]\d+)?(?:,\s*)?)+)", text):
        for part in re.split(r",\s*", m.group(1)):
            if re.match(r"^\d+$", part):
                pages.add(int(part))
    return pages


for cite in re.findall(r"\[(@[^\]]+)\]", survey):
    for item in cite.split(";"):
        m = re.match(r"\s*@([\w]+)(?:,\s*(.*))?", item)
        if not m:
            continue
        key, loc = m.group(1), m.group(2)
        if key not in bib_keys:
            problems.append(f"survey cites unknown key: {key}")
            continue
        if loc and re.search(r"pp?\.", loc):
            for pg in pages_in(loc):
                if pg not in pages_in(row_text[key]):
                    problems.append(f"page {pg} cited for {key} but not in its papers.csv row")

print("\n".join(sorted(set(problems))) or "All checks passed.")
sys.exit(1 if problems else 0)
