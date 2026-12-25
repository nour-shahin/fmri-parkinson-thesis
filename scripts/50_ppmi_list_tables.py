r"""List the PPMI tables in data/ppmi (names, size and column names only; no participant data).

For every .csv file found below data/ppmi (including unzipped sub-folders) it prints:
    path, number of rows, number of columns, and the column names
(only the first 60 column names for very wide tables, plus the total count).
Excel files (.xlsx) are opened read-only: every sheet is listed with its column names (header row only).
Other file types are listed by name and size only.

Run from the project folder:
    python scripts\50_ppmi_list_tables.py
The output contains no participant values, so it can be pasted into the chat.
It is also saved to results\ppmi_tables_overview.txt (column names and counts only).
"""
import csv
import sys
from pathlib import Path

ROOT = Path("data/ppmi")
MAX_COLS = 60

if not ROOT.exists():
    sys.exit("data/ppmi not found. Move the downloaded PPMI files into data\\ppmi\\clinical first.")

lines = []
for p in sorted(ROOT.rglob("*")):
    if not p.is_file():
        continue
    rel = p.relative_to(ROOT)
    if p.suffix.lower() == ".csv":
        try:
            with p.open("r", encoding="utf-8-sig", errors="replace", newline="") as f:
                reader = csv.reader(f)
                header = next(reader, [])
                n_rows = sum(1 for _ in reader)
        except Exception as e:
            lines.append(f"{rel}: could not read ({type(e).__name__})")
            continue
        shown = header[:MAX_COLS]
        more = f" ... (+{len(header) - MAX_COLS} more)" if len(header) > MAX_COLS else ""
        lines.append(f"{rel}: {n_rows} rows, {len(header)} columns")
        lines.append("    columns: " + ", ".join(shown) + more)
    elif p.suffix.lower() == ".xlsx":
        try:
            from openpyxl import load_workbook
            wb = load_workbook(p, read_only=True, data_only=True)
            for ws in wb.worksheets:
                header = next(ws.iter_rows(min_row=1, max_row=1, values_only=True), ())
                header = [str(h) for h in header if h is not None]
                shown = header[:MAX_COLS]
                more = f" ... (+{len(header) - MAX_COLS} more)" if len(header) > MAX_COLS else ""
                lines.append(f"{rel} [sheet: {ws.title}]: {len(header)} columns")
                lines.append("    columns: " + ", ".join(shown) + more)
            wb.close()
        except ImportError:
            lines.append(f"{rel}: .xlsx not read (run: pip install openpyxl)")
        except Exception as e:
            lines.append(f"{rel}: could not read ({type(e).__name__})")
    else:
        lines.append(f"{rel}: {p.suffix.lower() or 'no extension'}, {p.stat().st_size} bytes (not read)")

text = "\n".join(lines) if lines else "No files found under data/ppmi"
print(text)
Path("results").mkdir(exist_ok=True)
Path("results/ppmi_tables_overview.txt").write_text(text + "\n", encoding="utf-8")
