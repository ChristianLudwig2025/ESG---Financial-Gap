"""
2_11_assign_review.py

Writes who does the final review of each open row into a column `final_review` of the master
(Heiko or Christian). Open = the row carries a review fill that asks for a decision (abweichung_hoch,
abweichung, ueberzaehlig, tranche_neu, see C.REVIEW_FILLS). The split is per firm and comes from a
list, so one person sees all years of a firm. Open proposals in the sheet PROPOSAL_SHEET (those
without a note of the tranche run) get the same name in a column `final_review` there. Nothing
else changes.

Assignment: CSV (sep ";", UTF-8) with columns firm; final_review (further columns are ignored)

Safety (as in 2_8 to 2_10):
- dry run by default; --apply writes
- stops if the master is open in Excel (lock file ~$...)
- every firm with open rows or open proposals must be in the list, names only Heiko or Christian
- an existing final_review value is never overwritten with another name
- copies the old version to Rohdaten_final/_alt/ before writing
- after writing: all other cells of Ziele, Firmenjahre and the proposal sheet hold the same values,
  hyperlinks, fills and notes of Ziele are the same, Legende keeps its rows (one row added)
- appends counts per person to Rohdaten_final/Pruefaufteilung_log.csv

Reads:  latest Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<...>.xlsx; assignment list
Writes: the same file, backup Rohdaten_final/_alt/<name>_vor_2_11_<timestamp>.xlsx;
        Rohdaten_final/Pruefaufteilung_log.csv (appended)
Run:    .venv/Scripts/python.exe Codes/2_build/2_11_assign_review.py <assignment.csv> [--apply]
"""
import csv
import shutil
import sys
from copy import copy
from datetime import datetime
from pathlib import Path

import openpyxl
import pandas as pd
from openpyxl.styles import Alignment

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

APPLY = "--apply" in sys.argv
ASSIGN = Path([a for a in sys.argv[1:] if not a.startswith("--")][0])
COLUMN = "final_review"
PEOPLE = {"Heiko", "Christian"}
OPEN_RGB = {C.REVIEW_FILLS[k][0] for k in ("abweichung_hoch", "abweichung", "ueberzaehlig", "tranche_neu")}
PROPOSAL_SHEET = "Fehlende Ziele (Vorschlag)"
LEGEND_AFTER = "Zeilen ohne goal"               # the new Legende row goes below this one


def say(msg):
    print(msg, flush=True)


def marks(ws, skip_col):
    """Fills and notes of a sheet outside column skip_col: {(row, col): rgb}, {(row, col): text}."""
    fills, notes = {}, {}
    for row in ws.iter_rows():
        for c in row:
            if c.column == skip_col:
                continue
            if c.fill.fill_type:
                fills[(c.row, c.column)] = str(c.fill.fgColor.rgb)
            if c.comment is not None:
                notes[(c.row, c.column)] = c.comment.text
    return fills, notes


masters = sorted(C.MASTER_DIR.glob(C.MASTER_GLOB))
assert masters, f"no master file in {C.MASTER_DIR}"
MASTER = masters[-1]
locks = [p for p in C.MASTER_DIR.glob("~$*") if MASTER.name.endswith(p.name[2:])]
assert not locks, f"{MASTER.name} is open in Excel ({locks[0].name}): close it first"

a = pd.read_csv(ASSIGN, sep=";", dtype=str, keep_default_na=False, encoding="utf-8-sig")
assert {"firm", "final_review"} <= set(a.columns), f"columns: {list(a.columns)}"
assert a["firm"].is_unique, "a firm twice in the assignment list"
assert set(a["final_review"]) <= PEOPLE, f"names: {sorted(set(a['final_review']))}"
who = dict(zip(a["firm"], a["final_review"]))

# ---- Plan -----------------------------------------------------------------------------------------
wb = openpyxl.load_workbook(MASTER)
ws = wb["Ziele"]
header = [c.value for c in ws[1]]
fi = header.index("firm")
plan = {}                                         # excel row -> name
for row in ws.iter_rows(min_row=2):
    if any(c.fill.fill_type and c.fill.fgColor.rgb in OPEN_RGB for c in row):
        firm = row[fi].value
        assert firm in who, f"firm {firm!r} (row {row[0].row}) has open rows but is not in the list"
        plan[row[0].row] = who[firm]
col = header.index(COLUMN) + 1 if COLUMN in header else len(header) + 1
if COLUMN in header:
    for r, name in plan.items():
        now = ws.cell(r, col).value
        assert now in (None, "", name), f"row {r}: {COLUMN} is {now!r}, planned {name!r} (not overwritten)"

wp = wb[PROPOSAL_SHEET]
ph = [c.value for c in wp[1]]
tcol = [i for i, h in enumerate(ph) if isinstance(h, str) and h.startswith("Tranchenlauf")]
assert len(tcol) <= 1
pfirm = ph.index("Firma")
pcol = ph.index(COLUMN) + 1 if COLUMN in ph else len(ph) + 1
pplan = {}
for row in wp.iter_rows(min_row=2):
    if tcol and row[tcol[0]].value not in (None, ""):
        continue                                  # covered by the tranche run, nothing to decide
    firm = row[pfirm].value
    assert firm in who, f"proposal row {row[0].row}: firm {firm!r} not in the list"
    pplan[row[0].row] = who[firm]

count = pd.DataFrame({"Ziele (Zeilen)": pd.Series(plan).value_counts(),
                      "Vorschläge": pd.Series(pplan).value_counts()}).fillna(0).astype(int)
say(f"Read {MASTER.name}: {ws.max_row - 1} rows, {len(plan)} open; {ASSIGN.name}: {len(a)} firms")
say(count.to_string())
if not APPLY:
    say("\nDry run: nothing written. Run again with --apply.")
    sys.exit(0)

# ---- Backup, write, save ----------------------------------------------------------------------------
stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
backup = C.MASTER_DIR / "_alt" / f"{MASTER.stem}_vor_2_11_{stamp}.xlsx"
backup.parent.mkdir(exist_ok=True)
shutil.copy2(MASTER, backup)
say(f"\nBackup: {backup}")

fills_before, notes_before = marks(ws, col)
links_before = {(c.coordinate, str(c.hyperlink.target)) for row in ws.iter_rows() for c in row if c.hyperlink}
for sheet, c_, width in ((ws, col, 14), (wp, pcol, 14)):
    h = sheet.cell(1, c_)
    if h.value is None:
        h.value = COLUMN
        h._style = copy(sheet.cell(1, c_ - 1)._style)
        sheet.column_dimensions[openpyxl.utils.get_column_letter(c_)].width = width
    if sheet.auto_filter.ref:
        first, _ = sheet.auto_filter.ref.split(":")
        sheet.auto_filter.ref = f"{first}:{openpyxl.utils.get_column_letter(c_)}{sheet.max_row}"
for r, name in plan.items():
    ws.cell(r, col).value = name
for r, name in pplan.items():
    wp.cell(r, pcol).value = name

wl = wb["Legende"]
legend_old = [[c.value for c in row] for row in wl.iter_rows()]
text = (f"Wer die markierten Zeilen abschließend prüft (Heiko oder Christian). Aufgeteilt je Firma, alle "
        f"Jahre bei einer Person, ungefähr gleich viel Arbeit, selbst codierte Firmen prüft die andere "
        f"Person. Gilt auch für die offenen Vorschläge im Blatt '{PROPOSAL_SHEET}'. Auf den eigenen Namen "
        f"filtern. (2_11_assign_review.py, Stand {datetime.now():%d.%m.%Y})")
hit = [row[0].row for row in wl.iter_rows(min_col=1, max_col=1) if row[0].value == COLUMN]
if hit:
    r_leg, inserted = hit[0], False
else:
    after = [row[0].row for row in wl.iter_rows(min_col=1, max_col=1) if row[0].value == LEGEND_AFTER]
    assert len(after) == 1, f"Legende: row '{LEGEND_AFTER}' not found"
    r_leg, inserted = after[0] + 1, True
    wl.insert_rows(r_leg)
    for ci in (1, 2):
        wl.cell(r_leg, ci)._style = copy(wl.cell(r_leg - 1, ci)._style)
wl.cell(r_leg, 1, COLUMN)
wl.cell(r_leg, 2, text).alignment = Alignment(wrap_text=True, vertical="top")

C.keep_review_notes(wb)
wb.save(MASTER)

# ---- Verify -----------------------------------------------------------------------------------------
old_z = pd.read_excel(backup, sheet_name="Ziele")
new_z = pd.read_excel(MASTER, sheet_name="Ziele")
keep_z = [c for c in old_z.columns if c != COLUMN]
assert list(new_z.columns) == keep_z + [COLUMN], f"columns of Ziele: {list(new_z.columns)[-3:]}"
pd.testing.assert_frame_equal(old_z[keep_z].astype(str), new_z[keep_z].astype(str))
got ={i + 2: v for i, v in new_z[COLUMN].items() if isinstance(v, str) and v}
assert all(got.get(r) == n for r, n in plan.items()), "a planned name is missing in Ziele"
pd.testing.assert_frame_equal(pd.read_excel(backup, sheet_name="Firmenjahre").astype(str),
                              pd.read_excel(MASTER, sheet_name="Firmenjahre").astype(str))
old_p = pd.read_excel(backup, sheet_name=PROPOSAL_SHEET, dtype=str, keep_default_na=False)
new_p = pd.read_excel(MASTER, sheet_name=PROPOSAL_SHEET, dtype=str, keep_default_na=False)
keep = [c for c in old_p.columns if c != COLUMN]
pd.testing.assert_frame_equal(old_p[keep], new_p[keep])
assert all(new_p.at[r - 2, COLUMN] == n for r, n in pplan.items()), "a planned name is missing in the proposals"
wb_new = openpyxl.load_workbook(MASTER)
ws_new = wb_new["Ziele"]
fills_after, notes_after = marks(ws_new, col)
links_after = {(c.coordinate, str(c.hyperlink.target)) for row in ws_new.iter_rows() for c in row if c.hyperlink}
assert links_after == links_before, "hyperlinks moved or changed"
assert notes_after == notes_before, "notes in Ziele changed"
assert fills_after == fills_before, "fills in Ziele changed"
legend_new = [[c.value for c in row] for row in wb_new["Legende"].iter_rows()]
if inserted:
    legend_new = legend_new[:r_leg - 1] + legend_new[r_leg:]
else:
    legend_new[r_leg - 1] = legend_old[r_leg - 1]
assert legend_new == legend_old, "other rows of Legende changed"
say(f"Check passed: only column {COLUMN} written ({len(plan)} rows in Ziele, {len(pplan)} proposals), "
    f"other values, {len(links_after)} hyperlinks, {len(notes_after)} notes and the fills unchanged, Legende row added.")
say(f"Wrote  {MASTER}")

log = C.MASTER_DIR / "Pruefaufteilung_log.csv"
new = not log.exists()
with open(log, "a", encoding="utf-8-sig" if new else "utf-8", newline="") as fh:
    w = csv.writer(fh, delimiter=";")
    if new:
        w.writerow(["datum", "datei", "liste", "person", "zeilen_ziele", "vorschlaege"])
    for p in sorted(PEOPLE):
        w.writerow([stamp, MASTER.name, ASSIGN.name, p, sum(v == p for v in plan.values()),
                    sum(v == p for v in pplan.values())])
say(f"Logged {log}")
