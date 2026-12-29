"""
2_7_delete_rows.py

Deletes rows from the master by goal_id, for example rows a coder replaced with new ones.
Every other row stays as it is, in the same order and with the same formatting.

Safety:
- dry run by default: prints the rows it would delete; --apply writes
- stops if the master is open in Excel (lock file ~$...), because Excel would overwrite
  the change at the next save
- each goal_id must occur exactly once in the master
- stops if any formula could refer to a cell (openpyxl does not shift references); formulas
  without references are kept and Excel computes their value again at the next opening
- hyperlinks: a link left on an empty cell by an earlier row insertion (2_6) is moved back onto
  the cell below that holds its address; after deleting, every link gets its cell's new address
- copies the old version to Rohdaten_final/_alt/ before writing
- after writing, re-reads the file and checks that it equals the old one minus the deleted rows
- appends the deleted rows, with date and reason, to Rohdaten_final/Loeschungen.csv

Reads:  latest Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<...>.xlsx (sheet Ziele)
Writes: the same file, after copying it to Rohdaten_final/_alt/<name>_vor_2_7_<timestamp>.xlsx;
        Rohdaten_final/Loeschungen.csv (appended)
Run:    .venv/Scripts/python.exe Codes/2_build/2_7_delete_rows.py --ids 632 633 634 --reason "TEXT" [--apply]
"""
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
assert "--ids" in sys.argv and "--reason" in sys.argv, "usage: --ids ID [ID ...] --reason TEXT [--apply]"
i0 = sys.argv.index("--ids") + 1
IDS = []
for a in sys.argv[i0:]:
    if a.startswith("--"):
        break
    IDS.append(int(a))
REASON = sys.argv[sys.argv.index("--reason") + 1]
assert IDS, "no goal_id given"
assert len(set(IDS)) == len(IDS), "goal_id given twice"


def say(msg):
    print(msg, flush=True)


masters = sorted(C.MASTER_DIR.glob(C.MASTER_GLOB))
assert masters, f"no master file in {C.MASTER_DIR}"
MASTER = masters[-1]

# Excel's lock file is "~$" + the file name (long names lose their first characters).
locks = [p for p in C.MASTER_DIR.glob("~$*") if MASTER.name.endswith(p.name[2:])]
assert not locks, f"{MASTER.name} is open in Excel ({locks[0].name}): close it first"

z = pd.read_excel(MASTER, sheet_name="Ziele")
say(f"Read {MASTER.name}: {len(z)} rows")

# ---- Which rows --------------------------------------------------------------------------------
gid = pd.to_numeric(z["goal_id"], errors="coerce")
for i in IDS:
    n = int((gid == i).sum())
    assert n == 1, f"goal_id {i} occurs {n} times in the master (must be exactly once)"
drop = z[gid.isin(IDS)]
excel_rows = sorted(drop.index + 2)          # header is row 1
show = ["goal_id", "year", "firm", "goal", "is_STI_or_LTI", "achievement_pct", "coded_by"]
say(f"\nRows to delete ({len(drop)}), Excel rows {excel_rows}:")
say(drop[show].to_string())
say(f"Reason: {REASON}")

if not APPLY:
    say("\nDry run: nothing written. Run again with --apply to delete.")
    sys.exit(0)

# ---- Backup, delete, save ----------------------------------------------------------------------
stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
backup = C.MASTER_DIR / "_alt" / f"{MASTER.stem}_vor_2_7_{stamp}.xlsx"
backup.parent.mkdir(exist_ok=True)
shutil.copy2(MASTER, backup)
say(f"\nBackup: {backup}")

wb = openpyxl.load_workbook(MASTER)
ws = wb["Ziele"]
# openpyxl does not shift cell references in formulas when rows are deleted, and it saves
# formulas without their last computed value. So: stop on any formula that could refer to a
# cell; keep formulas without references (e.g. "=5/7*150%+2/7*100%"), whose value Excel
# computes again at the next opening.
formulas = []
for sh in wb.worksheets:
    for row in sh.iter_rows():
        for c in row:
            if isinstance(c.value, str) and c.value.startswith("="):
                assert not re.search(r"[A-Za-z]\$?\d|[!:]", c.value), \
                    f"formula with a cell reference in {sh.title}!{c.coordinate}: {c.value}; delete by hand in Excel"
                formulas.append((sh.title, c.row, c.column, c.value))
say(f"Formula cells without references: {len(formulas)} (kept, value recomputed by Excel)")
header = [c.value for c in ws[1]]
col_gid = header.index("goal_id") + 1
for r in excel_rows:                          # the sheet must hold the same ids in the same rows
    assert ws.cell(r, col_gid).value is not None and int(ws.cell(r, col_gid).value) in IDS, \
        f"Excel row {r} does not hold one of the goal_ids"

# Hyperlinks. openpyxl moves cell contents on insert/delete but leaves each hyperlink at its old
# row number, and on loading it writes a link's target into an empty cell. 2_6 (insert_rows)
# left links of the source column on empty cells of other firms. Put each such link back on
# the nearest cell below whose text is the link target (cells only move down on insert).
n_links_before = sum(1 for row in ws.iter_rows() for c in row if c.hyperlink)
moved = []
for r, col in sorted((c.row, c.column) for row in ws.iter_rows() for c in row if c.hyperlink):
    c = ws.cell(r, col)
    if r < 2 or not pd.isna(z.iat[r - 2, col - 1]):
        continue                              # link on a cell with text: leave it
    target = c.hyperlink.target
    c.hyperlink = None
    c.value = None                            # the cell is empty in Excel
    below = [rr for rr in range(r + 1, len(z) + 2)
             if str(z.iat[rr - 2, col - 1]).strip() == str(target).strip()
             and ws.cell(rr, col).hyperlink is None]
    assert below, f"no cell below row {r} holds the text of its link {target}"
    ws.cell(below[0], col).hyperlink = target
    moved.append((r, below[0], target))
say(f"Hyperlinks: {n_links_before} linked cells, {len(moved)} moved back onto their own cell")
for r, rr, t in moved:
    say(f"   row {r} -> {rr}: {t[:70]}")

n_links_in_deleted = sum(1 for r in excel_rows for c in ws[r] if c.hyperlink)
max_row_before = ws.max_row
for r in sorted(excel_rows, reverse=True):    # bottom up, so row numbers above stay valid
    ws.delete_rows(r)
for row in ws.iter_rows():                    # links move with their cells
    for c in row:
        if c.hyperlink:
            c.hyperlink.ref = c.coordinate
if ws.auto_filter.ref:                        # openpyxl does not shrink the filter range itself
    first, last = ws.auto_filter.ref.split(":")
    col = "".join(ch for ch in last if ch.isalpha())
    ws.auto_filter.ref = f"{first}:{col}{ws.max_row}"
if ws.freeze_panes:                           # shift the frozen pane like Excel does
    fp = ws.freeze_panes
    col = "".join(ch for ch in fp if ch.isalpha())
    row = int("".join(ch for ch in fp if ch.isdigit()))
    ws.freeze_panes = f"{col}{row - sum(r < row for r in excel_rows)}"
C.keep_review_notes(wb)                   # review notes (2_10) keep their size
wb.save(MASTER)
assert ws.max_row == max_row_before - len(excel_rows)

# ---- Verify ------------------------------------------------------------------------------------
z_new = pd.read_excel(MASTER, sheet_name="Ziele")
expected = z.drop(index=drop.index).reset_index(drop=True)
assert len(z_new) == len(z) - len(drop), f"row count {len(z_new)}, expected {len(z) - len(drop)}"
# Formula cells read as empty until Excel recomputes them: compare their formula text instead.
wb_new = openpyxl.load_workbook(MASTER)
for sheet, r, c, f in formulas:
    assert r not in excel_rows or sheet != "Ziele", f"formula in a deleted row {r}"
    r_new = r - sum(d < r for d in excel_rows) if sheet == "Ziele" else r
    assert wb_new[sheet].cell(r_new, c).value == f, f"formula {sheet} row {r} not kept"
    if sheet == "Ziele":
        expected.iat[r_new - 2, c - 1] = z_new.iat[r_new - 2, c - 1]
        say(f"   formula {sheet}!{openpyxl.utils.get_column_letter(c)}{r} -> row {r_new}: {f}")
pd.testing.assert_frame_equal(z_new.astype(str), expected.astype(str), check_dtype=False)
# Every hyperlink sits on a cell whose text is its target (local files: same file name).
n_links_after = 0
for row in wb_new["Ziele"].iter_rows(min_row=2):
    for c in row:
        if c.hyperlink:
            n_links_after += 1
            v, t = z_new.iat[c.row - 2, c.column - 1], str(c.hyperlink.target)
            assert not pd.isna(v), f"hyperlink on an empty cell {c.coordinate}: {t}"
            assert str(v).strip() == t.strip() or str(v).rsplit("/", 1)[-1] == t.rsplit("/", 1)[-1], \
                f"hyperlink {c.coordinate} points to {t}, cell text is {v}"
assert n_links_after == n_links_before - n_links_in_deleted, \
    f"hyperlinks {n_links_before} -> {n_links_after}, deleted rows held {n_links_in_deleted}"
say(f"Hyperlinks checked: {n_links_after}, each on the cell with its own address")
for sheet in ["Firmenjahre", "Legende"]:
    a = pd.read_excel(backup, sheet_name=sheet).astype(str)
    b = pd.read_excel(MASTER, sheet_name=sheet).astype(str)
    pd.testing.assert_frame_equal(a, b)
say("Check passed: the file equals the old one minus the deleted rows; other sheets unchanged.")

# ---- Log ---------------------------------------------------------------------------------------
LOG = C.MASTER_DIR / "Loeschungen.csv"
log = drop.assign(geloescht_am=stamp, datei=MASTER.name, excel_zeile_vorher=drop.index + 2, grund=REASON)
log = log[["geloescht_am", "datei", "excel_zeile_vorher", "grund"] + list(z.columns)]
new_log = not LOG.exists()                   # BOM (for Excel) only when the file is created
log.to_csv(LOG, mode="a", header=new_log, index=False, sep=";",
           encoding="utf-8-sig" if new_log else "utf-8")

say(f"\nDeleted {len(drop)} rows from {MASTER.name}: {len(z)} -> {len(z_new)} rows")
say(f"Wrote  {MASTER}")
say(f"Logged {LOG}")
