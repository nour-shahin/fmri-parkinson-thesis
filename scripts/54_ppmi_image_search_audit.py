r"""Audit of the IDA image-search export (aggregate counts only).

Input: data/ppmi/imaging_search.csv  (the 'CSV Download' button on the Advanced Search Results page).
This file contains participant IDs, so it stays local; this script prints only counts, series descriptions
(which describe scan protocols, not people) and column names. Output is also saved to results/ppmi_image_search_audit.txt.

Run from the project folder:
    python scripts\54_ppmi_image_search_audit.py
"""
import re
from pathlib import Path

import pandas as pd

F = Path("data/ppmi/imaging_search.csv")
lines = []


def out(text=""):
    print(text)
    lines.append(text)


def show(obj, title):
    out(title)
    out(obj.to_string())
    out()


if not F.exists():
    raise SystemExit("data/ppmi/imaging_search.csv not found. Use 'CSV Download' on the Advanced Search Results page.")

df = pd.read_csv(F, low_memory=False)
cols = list(df.columns)
out(f"Columns in the file ({len(cols)}): {', '.join(cols)}")
out(f"Rows (images): {len(df)}")
out()


def pick(exact, contains=(), exclude=("age", "sex")):
    low = {c: c.lower().replace("_", " ").strip() for c in cols}
    for e in exact:
        for c, l in low.items():
            if l == e:
                return c
    for k in contains:
        for c, l in low.items():
            if k in l and not any(x in l for x in exclude):
                return c
    return None


subj = pick(["subject id", "subject", "patno"], ["subject"])
group = pick(["research group", "group"], ["group"])
visit = pick(["visit"], ["visit"])
desc = pick(["description", "series description"], ["description"])
date = pick(["acq date", "acquisition date", "study date"], ["acq date", "date"])
typ = pick(["type", "image type"], ["type"])
out(f"Detected: subject={subj}, group={group}, visit={visit}, description={desc}, date={date}, type={typ}")
out()
if not (subj and desc):
    raise SystemExit("Could not find the subject and description columns; send me the column list above.")

out(f"Unique subjects in the file: {df[subj].nunique()}")
out()
show(df[desc].value_counts().head(30).rename("images"), "1. Series descriptions (top 30)")

pat = re.compile(r"rs[-_ ]?f?mri|rest(ing)?[-_ ]?state|resting|\brest\b", re.I)
df["_rs"] = df[desc].astype(str).map(lambda s: bool(pat.search(s)))
rs = df[df["_rs"]]
out(f"2. Images whose description looks like resting-state: {len(rs)} of {len(df)}; subjects: {rs[subj].nunique()}")
show(df[~df["_rs"]][desc].value_counts().head(15).rename("images"), "   Descriptions NOT counted as resting-state (top 15; check this list)")

if typ:
    show(rs[typ].value_counts(dropna=False).rename("images"), "3. Image type among resting-state images")
if group:
    show(rs.groupby(group, dropna=False)[subj].agg(images="size", subjects="nunique"), "4. Resting-state images and subjects per group")
    if visit:
        sv = rs.drop_duplicates([subj, visit])
        show(pd.crosstab(sv[visit].astype(str), sv[group].astype(str)), "5. Subject-visits with a resting-state image: visit (rows) by group (columns)")
        first = rs.assign(_v=rs[visit].astype(str)).groupby(subj, as_index=False).first()
        show(pd.crosstab(first["_v"], first[group].astype(str)), "6. First listed visit per subject (rows) by group (columns)")
if visit:
    per = rs.groupby([subj, visit]).size()
    show(per.value_counts().sort_index().rename("subject-visits"), "7. Resting-state images per subject-visit (2 usually means a pair of runs)")
if date:
    years = pd.to_datetime(rs[date], errors="coerce", format="mixed").dt.year
    show(years.value_counts().sort_index().rename("images"), "8. Resting-state images per acquisition year")

Path("results").mkdir(exist_ok=True)
Path("results/ppmi_image_search_audit.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
out("Saved to results/ppmi_image_search_audit.txt")
