"""
2_8_edit_cells.py

Changes single cells of the master from a list of edits. Each edit names the row by goal_id and
firm (goal_ids can be duplicated across firms by mistake), the column, the value it expects to
find there and the new value. An edit whose old value does not match stops the run, so an edit
list never overwrites something a coder changed in the meantime.

Edit list: CSV (sep ";", UTF-8) with columns goal_id; firm; column; old; new; reason
           old/new as text; empty = empty cell; numbers with a decimal point.

Safety (as in 2_7):
- dry run by default; --apply writes
- stops if the master is open in Excel (lock file ~$...)
- stops on formulas that could refer to cells; formulas without references are kept
- copies the old version to Rohdaten_final/_alt/ before writing
- after writing, every cell must equal the old file with the edits applied, every hyperlink must
  sit on the cell holding its address, the other sheets must be unchanged
- appends every edit to Rohdaten_final/Korrekturen_log.csv

Reads:  latest Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<...>.xlsx (sheet Ziele); edit list
Writes: the same file, backup Rohdaten_final/_alt/<name>_vor_2_8_<timestamp>.xlsx;
        Rohdaten_final/Korrekturen_log.csv (appended)
Run:    .venv/Scripts/python.exe Codes/2_build/2_8_edit_cells.py <edits.csv> [--apply]
"""
import math
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

import openpyxl
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

APPLY = "--apply" in sys.argv
EDITS = Path([a for a in sys.argv[1:] if not a.startswith("--")][0])
NUMERIC = {"goal_id", "year", "achievement_pct", "achievement_indicator", "weight_pct", "ESG_weight",
           "target_value", "target_baseline_year", "target_horizon_year"}
INTEGER = {"goal_id", "year", "target_baseline_year", "target_horizon_year"}


def say(msg):
    print(msg, flush=True)


def norm(v):
    """Comparable text of a cell value: empty -> "", numbers -> shortest form (1 == 1.0)."""
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return ""
    s = str(v).strip()
    try:
        return f"{float(s):.12g}"
    except ValueError:
        return s


def typed(column, text):
    """Value to write: number for numeric columns, else text; "" -> empty cell."""
    if text == "":
        return None
    if column in NUMERIC:
        try:
            x = float(text)
            return int(x) if column in INTEGER and x.is_integer() else x
        except ValueError:
            return text                      # e.g. "n.a."
    return text


masters = sorted(C.MASTER_DIR.glob(C.MASTER_GLOB))
assert masters, f"no master file in {C.MASTER_DIR}"
MASTER = masters[-1]
locks = [p for p in C.MASTER_DIR.glob("~$*") if MASTER.name.endswith(p.name[2:])]
assert not locks, f"{MASTER.name} is open in Excel ({locks[0].name}): close it first"

z = pd.read_excel(MASTER, sheet_name="Ziele")
ed = pd.read_csv(EDITS, sep=";", dtype=str, keep_default_na=False, encoding="utf-8-sig")
assert list(ed.columns) == ["goal_id", "firm", "column", "old", "new", "reason"], f"columns: {list(ed.columns)}"
say(f"Read {MASTER.name}: {len(z)} rows; {EDITS.name}: {len(ed)} edits")

# ---- Locate each edit and check the old value ---------------------------------------------------
gid = pd.to_numeric(z["goal_id"], errors="coerce")
rows = []
for e in ed.itertuples():
    assert e.column in z.columns, f"unknown column {e.column}"
    hit = z.index[(gid == float(e.goal_id)) & (z["firm"].astype(str) == e.firm)]
    assert len(hit) == 1, f"goal_id {e.goal_id} / {e.firm}: {len(hit)} rows (must be 1)"
    i = hit[0]
    now = z.at[i, e.column]
    assert norm(now) == norm(e.old), \
        f"goal_id {e.goal_id} {e.firm} {e.column}: expected {e.old!r}, found {now!r}"
    rows.append((i, e))
cells = [(i, e.column) for i, e in rows]
assert len(set(cells)) == len(cells), "two edits for the same cell"

show = pd.DataFrame([{"excel_row": i + 2, "goal_id": e.goal_id, "firm": e.firm[:28],
                      "year": z.at[i, "year"], "goal": str(z.at[i, "goal"])[:28], "column": e.column,
                      "old": e.old, "new": e.new} for i, e in rows])
pd.set_option("display.width", 220)
say(show.to_string(index=False))
if not APPLY:
    say("\nDry run: nothing written. Run again with --apply.")
    sys.exit(0)

# ---- Backup, edit, save ---------------------------------------------------------------------------
stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
backup = C.MASTER_DIR / "_alt" / f"{MASTER.stem}_vor_2_8_{stamp}.xlsx"
backup.parent.mkdir(exist_ok=True)
shutil.copy2(MASTER, backup)
say(f"\nBackup: {backup}")

wb = openpyxl.load_workbook(MASTER)
ws = wb["Ziele"]
formulas = []
for sh in wb.worksheets:
    for row in sh.iter_rows():
        for c in row:
            if isinstance(c.value, str) and c.value.startswith("="):
                assert not re.search(r"[A-Za-z]\$?\d|[!:]", c.value), \
                    f"formula with a cell reference in {sh.title}!{c.coordinate}: {c.value}"
                formulas.append((sh.title, c.row, c.column, c.value))
# A hyperlink on an empty cell would get its address written into the cell by openpyxl.
for row in ws.iter_rows(min_row=2):
    for c in row:
        if c.hyperlink:
            assert not pd.isna(z.iat[c.row - 2, c.column - 1]), \
                f"hyperlink on an empty cell {c.coordinate}: run 2_7's link repair first"
header = [c.value for c in ws[1]]
for i, e in rows:
    c = ws.cell(i + 2, header.index(e.column) + 1)
    assert not (isinstance(c.value, str) and c.value.startswith("=")), f"{c.coordinate} is a formula"
    assert norm(c.value) == norm(e.old), f"sheet cell {c.coordinate} holds {c.value!r}, expected {e.old!r}"
    c.value = typed(e.column, e.new)
C.keep_review_notes(wb)                   # review notes (2_10) keep their size
wb.save(MASTER)

# ---- Verify ---------------------------------------------------------------------------------------
z_new = pd.read_excel(MASTER, sheet_name="Ziele")
expected = z.copy().astype(object)
for i, e in rows:
    expected.at[i, e.column] = typed(e.column, e.new)
wb_new = openpyxl.load_workbook(MASTER)
for sheet, r, c, f in formulas:                # formulas read as empty until Excel recomputes
    assert wb_new[sheet].cell(r, c).value == f, f"formula {sheet} row {r} not kept"
    if sheet == "Ziele":
        expected.iat[r - 2, c - 1] = z_new.iat[r - 2, c - 1]
assert z_new.shape == z.shape, f"shape {z_new.shape}, expected {z.shape}"
diff = z_new.map(norm) != expected.map(norm)
assert not diff.to_numpy().any(), f"unexpected differences: {diff.sum()[diff.sum() > 0].to_dict()}"
n_links = 0
for row in wb_new["Ziele"].iter_rows(min_row=2):
    for c in row:
        if c.hyperlink:
            n_links += 1
            v, t = z_new.iat[c.row - 2, c.column - 1], str(c.hyperlink.target)
            assert not pd.isna(v), f"hyperlink on an empty cell {c.coordinate}"
            assert str(v).strip() == t.strip() or str(v).rsplit("/", 1)[-1] == t.rsplit("/", 1)[-1], \
                f"hyperlink {c.coordinate} points to {t}, cell text is {v}"
for sheet in ["Firmenjahre", "Legende"]:
    pd.testing.assert_frame_equal(pd.read_excel(backup, sheet_name=sheet).astype(str),
                                  pd.read_excel(MASTER, sheet_name=sheet).astype(str))
say(f"Check passed: only the {len(rows)} listed cells changed; {len(formulas)} formula(s) kept; "
    f"{n_links} hyperlinks on their own cells; other sheets unchanged.")

# ---- Log ------------------------------------------------------------------------------------------
LOG = C.MASTER_DIR / "Korrekturen_log.csv"
log = pd.DataFrame([{"geaendert_am": stamp, "datei": MASTER.name, "excel_row": i + 2,
                     "goal_id": e.goal_id, "firm": e.firm, "year": z.at[i, "year"], "column": e.column,
                     "old": e.old, "new": e.new, "reason": e.reason} for i, e in rows])
new_log = not LOG.exists()
log.to_csv(LOG, mode="a", header=new_log, index=False, sep=";", encoding="utf-8-sig" if new_log else "utf-8")
say(f"Wrote  {MASTER}")
say(f"Logged {LOG}")
