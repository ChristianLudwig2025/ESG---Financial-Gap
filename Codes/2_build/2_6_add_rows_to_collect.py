"""
2_6_add_rows_to_collect.py

Turns each "NOCH ZU ERHEBEN" placeholder row of the master into a block of empty target rows
with the identifying columns filled in, so a coder only types the targets. Rows already
coded are not touched. Placeholders of firm-years marked as "no targets disclosed" (comment
gives the reason) are left alone.

Block size: number of targets of the same firm in the nearest other year; if the firm has
no other year, the median number of targets per firm-year. Surplus rows are deleted by the
coder (2_4 lists every row whose goal is still empty, rule I05).

Filled in each new row: goal_id (new, unique), year, index and index_coded (Eikon index at
the start of the year), firm, isin, coded_by, source_sheet, review (instruction).

Reads:  latest Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<date>.xlsx
Writes: the same file (rows inserted), after copying the old version to
        Rohdaten_final/_alt/<name>_vor_2_6_<timestamp>.xlsx
Run:    .venv/Scripts/python.exe Codes/2_build/2_6_add_rows_to_collect.py [--coder NAME] [--apply]
"""
import shutil
import sys
from copy import copy
from datetime import datetime
from pathlib import Path

import openpyxl
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

APPLY = "--apply" in sys.argv
CODER = sys.argv[sys.argv.index("--coder") + 1] if "--coder" in sys.argv else "Christian"
TO_COLLECT = "NOCH ZU ERHEBEN"          # start of the review text of a real placeholder
REVIEW_NEW = ("NEU 2_6: Ziele aus dem Verguetungsbericht eintragen (Quelle mit Seite in source); "
              "ueberzaehlige Zeilen loeschen, fehlende darunter einfuegen")


def say(msg):
    print(msg, flush=True)


masters = sorted(C.MASTER_DIR.glob(C.MASTER_GLOB))
assert masters, f"no master file in {C.MASTER_DIR}"
MASTER = masters[-1]
z = pd.read_excel(MASTER, sheet_name="Ziele")
say(f"Read {MASTER.name}: {len(z)} rows")

# ---- Which placeholders, how many rows each ---------------------------------------------------
goals = z[z["goal"].notna()]
n_per_fy = goals.groupby(["isin", "year"]).size()
median_n = int(n_per_fy.median())
ph = z[z["goal"].isna() & z["review"].astype(str).str.startswith(TO_COLLECT)].copy()
skipped = z[z["goal"].isna() & ~z.index.isin(ph.index)]
assert ph["isin"].notna().all(), "placeholder without ISIN"
assert not ph.duplicated(["year", "isin"]).any(), "two placeholders for one firm-year"


# Firms marked "no targets" (with a reason in comments) in another year AND without coded
# targets in any year (structural, e.g. no Vorstand, profit formula): probably the same here,
# so one row with that hint instead of a block. A firm with targets in some year (no report
# only after a delisting) gets a normal block.
no_targets = {r["isin"]: (int(r["year"]), str(r["comments"])[:120])
              for _, r in skipped.iterrows()
              if pd.notna(r["isin"]) and pd.notna(r["comments"])
              and r["isin"] not in set(goals["isin"])}


def block_size(isin, year):
    if isin in no_targets:
        return 1, f"keine Ziele {no_targets[isin][0]}"
    if isin not in n_per_fy.index.get_level_values(0):
        return median_n, "Median aller Firmenjahre"
    other = n_per_fy.loc[isin]
    nearest = min(other.index, key=lambda y: (abs(y - year), -y))
    return int(other.loc[nearest]), f"wie {nearest}"


if ph.empty:
    say("No 'NOCH ZU ERHEBEN' placeholders left: nothing to do.")
    sys.exit(0)
ph["n_rows"], ph["basis"] = zip(*[block_size(i, y) for i, y in zip(ph["isin"], ph["year"])])
plan = ph[["year", "index", "firm", "isin", "n_rows", "basis"]]
say(f"\nPlaceholders to expand: {len(ph)}; left alone (no targets disclosed): {len(skipped)}")
say(plan.to_string(index=False))
n_new = int((ph["n_rows"] - 1).sum())
say(f"\nRows to insert: {n_new} (each placeholder row becomes the first row of its block)")

if not APPLY:
    say("\nDry run: nothing written. Run with --apply.")
    sys.exit(0)

# ---- Write -----------------------------------------------------------------------------
backup_dir = C.MASTER_DIR / "_alt"
backup_dir.mkdir(exist_ok=True)
backup = backup_dir / f"{MASTER.stem}_vor_2_6_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
shutil.copy2(MASTER, backup)

wb = openpyxl.load_workbook(MASTER)
ws = wb["Ziele"]
header = [c.value for c in ws[1]]
col = {name: i + 1 for i, name in enumerate(header)}
next_id = int(pd.to_numeric(z["goal_id"], errors="coerce").max()) + 1

# bottom-up, so the row numbers of the placeholders above stay valid
for i in sorted(ph.index, reverse=True):
    r = i + 2
    p = ph.loc[i]
    assert ws.cell(r, col["isin"]).value == p["isin"], f"row {r} is not the placeholder"
    fill = {"year": int(p["year"]), "index": p["index"], "index_coded": p["index"],
            "firm": p["firm"], "isin": p["isin"], "coded_by": CODER,
            "source_sheet": ws.cell(r, col["source_sheet"]).value, "review": REVIEW_NEW}
    if p["isin"] in no_targets:
        y0, why = no_targets[p["isin"]]
        fill["review"] = (f"NEU 2_6: {y0} keine Ziele ({why}). Pruefen, ob das auch {int(p['year'])} "
                          f"gilt; dann goal = 'keine Ziele offengelegt' mit Grund in comments")
    for name, v in fill.items():                       # the placeholder row itself
        ws.cell(r, col[name]).value = v
    k = int(p["n_rows"]) - 1
    if k == 0:
        continue
    ws.insert_rows(r + 1, k)
    for j in range(1, k + 1):
        for c in range(1, len(header) + 1):            # same look as the placeholder row
            src, dst = ws.cell(r, c), ws.cell(r + j, c)
            if src.has_style:
                dst._style = copy(src._style)
        for name, v in fill.items():
            ws.cell(r + j, col[name]).value = v
        ws.cell(r + j, col["goal_id"]).value = next_id
        next_id += 1

last_col = openpyxl.utils.get_column_letter(len(header))
ws.auto_filter.ref = f"A1:{last_col}{ws.max_row}"
# insert_rows moves cell contents but not the hyperlink addresses: without this, links stay at
# their old row numbers and land on other firms' cells (happened on 15.12.2026, see 2_7).
for row in ws.iter_rows():
    for c in row:
        if c.hyperlink:
            c.hyperlink.ref = c.coordinate
C.keep_review_notes(wb)                   # review notes (2_10) keep their size
wb.save(MASTER)

# ---- Verify ------------------------------------------------------------------------------
new = pd.read_excel(MASTER, sheet_name="Ziele")
assert len(new) == len(z) + n_new, f"rows {len(new)}, expected {len(z) + n_new}"
assert new["goal_id"].notna().all() == z["goal_id"].notna().all()
ids = new["goal_id"].dropna()
assert not ids.duplicated().any(), "duplicate goal_id after insert"
# every coded row is unchanged: same rows in the same order once the new rows are removed
is_new = new["review"].astype(str).str.startswith("NEU 2_6")
was_ph = z.index.isin(ph.index)
a = z.loc[~was_ph].reset_index(drop=True)
b = new.loc[~is_new].reset_index(drop=True)
assert a.shape == b.shape, f"untouched rows {a.shape} vs {b.shape}"
same = (a == b) | (a.isna() & b.isna())
assert same.all().all(), f"rows changed: {list(same.index[~same.all(axis=1)][:5])}"
blocks = new[new["review"].astype(str).str.startswith("NEU 2_6")].groupby(["year", "isin"]).size()
assert (blocks.values == ph.set_index(["year", "isin"]).loc[blocks.index, "n_rows"].values).all()

say(f"\nVerified: {len(new)} rows = {len(z)} + {n_new}; coded rows unchanged; goal_id unique; "
    f"{len(blocks)} blocks with the planned size.")
say(f"Backup  {backup}")
say(f"Wrote   {MASTER}")
