"""
2_10_mark_review.py

Marks cells and rows of the master for review: a fill colour per kind (C.REVIEW_FILLS) and the
proposal in a cell note (Excel comment, author C.NOTE_AUTHOR). No value is changed. Christian goes
through the marks in Excel and decides: to accept, he changes the value, to reject, he leaves it,
and in both cases he removes the fill. The changes are logged afterwards against the backup.

Mark list: CSV (sep ";", UTF-8, quoted fields may hold ";" and line breaks) with columns
           goal_id; firm; column; kind; note
           column = a master column, or ROW for the whole row (the note then goes on `goal`)
           kind   = a key of C.REVIEW_FILLS
           Several marks on one cell: the notes are joined. For the fill a cell mark beats a row
           mark, and among several kinds the first one in C.REVIEW_FILLS wins.
           Marks of an earlier run stay: a cell that already has a review fill keeps it if its
           kind comes first in C.REVIEW_FILLS, and a note already on the cell is kept with the
           new note appended (unless it already holds that text).
Proposals: --sheet <csv> (optional) writes that CSV to the sheet PROPOSAL_SHEET, replacing an
           older version, with two empty columns Entscheidung and Kommentar for Christian.

Safety (as in 2_8 and 2_9):
- dry run by default; --apply writes
- stops if the master is open in Excel (lock file ~$...)
- every goal_id must exist exactly once with the given firm, every column must exist
- copies the old version to Rohdaten_final/_alt/ before writing
- after writing: sheets Ziele and Firmenjahre hold the same values as before, the same
  hyperlinks sit on the same cells, Legende keeps its old rows (the colour legend is appended,
  or replaced if present), every planned cell carries its fill and note, the proposal sheet
  equals the CSV
- appends counts per kind to Rohdaten_final/Markierungen_log.csv

Reads:  latest Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<...>.xlsx; mark list; proposal list
Writes: the same file, backup Rohdaten_final/_alt/<name>_vor_2_10_<timestamp>.xlsx;
        Rohdaten_final/Markierungen_log.csv (appended)
Run:    .venv/Scripts/python.exe Codes/2_build/2_10_mark_review.py <marks.csv> [--sheet <proposals.csv>] [--apply]
"""
import csv
import shutil
import sys
from datetime import datetime
from pathlib import Path

import openpyxl
import pandas as pd
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

argv = sys.argv[1:]
SHEET_CSV = None
if "--sheet" in argv:
    i = argv.index("--sheet")
    SHEET_CSV = Path(argv[i + 1])
    del argv[i:i + 2]
APPLY = "--apply" in argv
MARKS = Path([a for a in argv if not a.startswith("--")][0])

KINDS = list(C.REVIEW_FILLS)                     # order = precedence
REVIEW_RGB = {rgb for rgb, _ in C.REVIEW_FILLS.values()}
LABELS = {"abweichung_hoch": "Orange, kräftig", "abweichung": "Orange, hell", "ueberzaehlig": "Rot",
          "tranche_neu": "Rot, hell (rosa)", "neu": "Grün", "geaendert": "Blau"}
assert set(LABELS) == set(KINDS), "every kind in C.REVIEW_FILLS needs a label"
RGB_KIND = {rgb: k for k, (rgb, _) in C.REVIEW_FILLS.items()}
MAX_CELL_NOTE = 32000                             # Excel's limit for one note is 32,767 characters
LEGEND_TITLE = "Farben der Prüfung (2_10_mark_review.py)"
PROPOSAL_SHEET = "Fehlende Ziele (Vorschlag)"
MAX_NOTE = 6000                                   # characters per note (Excel allows 32,767)


def say(msg):
    print(msg, flush=True)


# ---- Read master and lists ---------------------------------------------------------------------
masters = sorted(C.MASTER_DIR.glob(C.MASTER_GLOB))
assert masters, f"no master file in {C.MASTER_DIR}"
MASTER = masters[-1]
locks = [p for p in C.MASTER_DIR.glob("~$*") if MASTER.name.endswith(p.name[2:])]
assert not locks, f"{MASTER.name} is open in Excel ({locks[0].name}): close it first"

z = pd.read_excel(MASTER, sheet_name="Ziele")
marks = pd.read_csv(MARKS, sep=";", dtype=str, keep_default_na=False, encoding="utf-8-sig")
say(f"Read {MASTER.name}: {len(z)} rows; {MARKS.name}: {len(marks)} marks")
assert list(marks.columns) == ["goal_id", "firm", "column", "kind", "note"], f"columns: {list(marks.columns)}"
bad_kind = sorted(set(marks["kind"]) - set(KINDS))
assert not bad_kind, f"unknown kinds: {bad_kind}"
bad_col = sorted(set(marks["column"]) - set(z.columns) - {"ROW"})
assert not bad_col, f"unknown columns: {bad_col}"
proposals = None
if SHEET_CSV:
    proposals = pd.read_csv(SHEET_CSV, sep=";", dtype=str, keep_default_na=False, encoding="utf-8-sig")
    assert "Entscheidung" not in proposals.columns
    proposals["Entscheidung"] = ""
    proposals["Kommentar"] = ""
    say(f"Proposal sheet: {len(proposals)} rows from {SHEET_CSV.name}")

# ---- Plan: fill and note per cell --------------------------------------------------------------
gid = pd.to_numeric(z["goal_id"], errors="coerce")
header = list(z.columns)
goal_ci = header.index("goal") + 1
cell_kinds, row_kinds, notes = {}, {}, {}      # (excel_row, col) -> kinds; excel_row -> kinds; cell -> notes
for m in marks.to_dict("records"):
    hit = z.index[(gid == float(m["goal_id"])) & (z["firm"].astype(str) == m["firm"])]
    assert len(hit) == 1, f"goal_id {m['goal_id']} / {m['firm']}: {len(hit)} rows (must be 1)"
    r = int(hit[0]) + 2
    if m["column"] == "ROW":
        row_kinds.setdefault(r, set()).add(m["kind"])
        cell = (r, goal_ci)
    else:
        cell = (r, header.index(m["column"]) + 1)
        cell_kinds.setdefault(cell, set()).add(m["kind"])
    if m["note"].strip():
        notes.setdefault(cell, []).append(m["note"].strip())


def first(kinds):
    return min(kinds, key=KINDS.index)


fills = {}                                       # (excel_row, col) -> kind
for r, ks in row_kinds.items():
    for ci in range(1, len(header) + 1):
        fills[(r, ci)] = first(ks)
for cell, ks in cell_kinds.items():
    fills[cell] = first(ks)
note_text = {cell: "\n\n".join(ns)[:MAX_NOTE] for cell, ns in notes.items()}

count = pd.DataFrame([{"kind": k, "cells": sum(v == k for v in fills.values()),
                       "rows (whole row)": sum(first(ks) == k for ks in row_kinds.values())} for k in KINDS])
say(count.to_string(index=False))
say(f"Cells with a note: {len(note_text)}; longest note: {max(map(len, note_text.values()), default=0)} characters")

wb = openpyxl.load_workbook(MASTER)
ws = wb["Ziele"]
assert [c.value for c in ws[1]] == header, "sheet header differs from the data read"
kept = 0
for cell, kind in list(fills.items()):           # an earlier, stronger review fill stays
    c = ws.cell(*cell)
    old = RGB_KIND.get(c.fill.fgColor.rgb) if c.fill.fill_type else None
    if old and first({kind, old}) != kind:
        fills[cell] = old
        kept += 1
say(f"Planned cells that keep an earlier, stronger review fill: {kept}")
inserted = {r for r, ks in row_kinds.items() if ks & {"tranche_neu", "neu"}}   # rows Claude inserted (2_9):
other_fill = [(r, ci) for (r, ci) in fills                                      # a fill there is a copy of
              if r not in inserted and ws.cell(r, ci).fill.fill_type          # the anchor row's, no hint
              and ws.cell(r, ci).fill.fgColor.rgb not in REVIEW_RGB]
say(f"Planned cells that already have another fill (it is replaced, the note says so): {len(other_fill)}")
if not APPLY:
    say("\nDry run: nothing written. Run again with --apply.")
    sys.exit(0)

# ---- Backup, mark, save ------------------------------------------------------------------------
stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
backup = C.MASTER_DIR / "_alt" / f"{MASTER.stem}_vor_2_10_{stamp}.xlsx"
backup.parent.mkdir(exist_ok=True)
shutil.copy2(MASTER, backup)
say(f"\nBackup: {backup}")

links_before = {(c.coordinate, str(c.hyperlink.target)) for row in ws.iter_rows() for c in row if c.hyperlink}
for cell in other_fill:
    old = ws.cell(*cell).fill.fgColor.rgb
    hint = f"(Die Zelle war vorher farbig hinterlegt, Farbe {old}.)"
    note_text[cell] = (hint + "\n\n" + note_text.get(cell, "")).strip()
for (r, ci), kind in fills.items():
    ws.cell(r, ci).fill = PatternFill(fill_type="solid", fgColor=C.REVIEW_FILLS[kind][0])
for (r, ci), text in note_text.items():
    c = ws.cell(r, ci)
    if c.comment is not None:                    # keep the note already there (earlier run or a person)
        old = c.comment.text.rstrip()
        text = old if text.strip() in old else f"{old}\n\n{text}"[:MAX_CELL_NOTE]
    note_text[(r, ci)] = text                    # what the check below expects
    c.comment = Comment(text, C.NOTE_AUTHOR)

# Colour legend at the end of sheet Legende (replaced if an older one is there)
wl = wb["Legende"]
old_end = wl.max_row
for row in wl.iter_rows(min_col=1, max_col=1):
    if isinstance(row[0].value, str) and row[0].value.startswith(LEGEND_TITLE):
        old_end = row[0].row - 2                 # the block starts after one empty row
        wl.delete_rows(old_end + 1, wl.max_row - old_end)
        break
legend_old = [[c.value for c in row] for row in wl.iter_rows(max_row=old_end)]
r0 = old_end + 2
wl.cell(r0, 1, f"{LEGEND_TITLE}, Stand {datetime.now():%d.%m.%Y}").font = Font(bold=True)
for j, kind in enumerate(KINDS, start=1):
    a = wl.cell(r0 + j, 1, LABELS[kind])
    a.fill = PatternFill(fill_type="solid", fgColor=C.REVIEW_FILLS[kind][0])
    wl.cell(r0 + j, 2, C.REVIEW_FILLS[kind][1])
steps = [("Vorgehen", "Vorschlag in der Notiz lesen (Maus über die Zelle mit dem roten Dreieck). Übernehmen: "
          "Wert ändern. Ablehnen: Wert lassen. In beiden Fällen danach die Füllfarbe entfernen (Keine Füllung). "
          "Claude protokolliert die Änderungen danach durch Vergleich mit der Sicherung."),
         ("Ganze Zeilen", "Rot oder hellrot markierte Zeilen nicht von Hand löschen (die Hyperlinks verschieben "
          "sich sonst). Behalten: Füllfarbe entfernen. Streichen: Füllfarbe lassen und an den Anfang von "
          "comments 'STREICHEN:' schreiben. Claude löscht diese Zeilen dann mit 2_7.")]
if proposals is not None:
    steps.append((f"Blatt '{PROPOSAL_SHEET}'", "Ziele, die laut Prüfung im Master fehlen. In Spalte Entscheidung "
                  "ja oder nein eintragen. Claude fügt die angenommenen danach mit 2_9 ein."))
for k, (a, b) in enumerate(steps, start=len(KINDS) + 1):
    wl.cell(r0 + k, 1, a)
    wl.cell(r0 + k, 2, b).alignment = Alignment(wrap_text=True, vertical="top")

# Proposal sheet
if proposals is not None:
    if PROPOSAL_SHEET in wb.sheetnames:
        wb.remove(wb[PROPOSAL_SHEET])
    wp = wb.create_sheet(PROPOSAL_SHEET)
    wp.append(list(proposals.columns))
    for rec in proposals.itertuples(index=False):
        wp.append(list(rec))
    for c in wp[1]:
        c.font = Font(bold=True)
    wide = {"Vorschlag": 70, "Begründung": 70, "Zitat": 50, "Entscheidung": 14, "Kommentar": 30}
    for ci, name in enumerate(proposals.columns, start=1):
        wp.column_dimensions[openpyxl.utils.get_column_letter(ci)].width = wide.get(name, 16)
    for row in wp.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    wp.freeze_panes = "A2"
    wp.auto_filter.ref = wp.dimensions

C.keep_review_notes(wb)                   # review notes keep their size
wb.save(MASTER)

# ---- Verify ------------------------------------------------------------------------------------
for sheet in ["Ziele", "Firmenjahre"]:
    pd.testing.assert_frame_equal(pd.read_excel(backup, sheet_name=sheet).astype(str),
                                  pd.read_excel(MASTER, sheet_name=sheet).astype(str))
wb_new = openpyxl.load_workbook(MASTER)
ws_new = wb_new["Ziele"]
links_after = {(c.coordinate, str(c.hyperlink.target)) for row in ws_new.iter_rows() for c in row if c.hyperlink}
assert links_after == links_before, "hyperlinks moved or changed"
for (r, ci), kind in fills.items():
    assert ws_new.cell(r, ci).fill.fgColor.rgb == C.REVIEW_FILLS[kind][0], f"fill missing at row {r}, col {ci}"
for (r, ci), text in note_text.items():
    c = ws_new.cell(r, ci)
    assert c.comment is not None and c.comment.text.strip() == text.strip(), f"note missing at row {r}, col {ci}"
legend_new = [[c.value for c in row] for row in wb_new["Legende"].iter_rows(max_row=old_end)]
assert legend_new == legend_old, "old rows of Legende changed"
if proposals is not None:
    back = pd.read_excel(MASTER, sheet_name=PROPOSAL_SHEET, dtype=str, keep_default_na=False)
    assert back.shape == proposals.shape, f"proposal sheet {back.shape} vs {proposals.shape}"
    assert (back.columns == proposals.columns).all()
say(f"Check passed: values of Ziele and Firmenjahre unchanged, {len(links_after)} hyperlinks in place, "
    f"{len(fills)} cells filled, {len(note_text)} notes, Legende extended"
    + (f", sheet '{PROPOSAL_SHEET}' with {len(proposals)} rows." if proposals is not None else "."))
say(f"Wrote  {MASTER}")

log = C.MASTER_DIR / "Markierungen_log.csv"
new = not log.exists()
with open(log, "a", encoding="utf-8-sig" if new else "utf-8", newline="") as fh:
    w = csv.writer(fh, delimiter=";")
    if new:
        w.writerow(["datum", "datei", "liste", "art", "zellen", "ganze_zeilen", "notizen", "vorschlagsblatt"])
    for k in KINDS:
        w.writerow([stamp, MASTER.name, MARKS.name, k, sum(v == k for v in fills.values()),
                    sum(first(ks) == k for ks in row_kinds.values()), len(note_text),
                    len(proposals) if proposals is not None else ""])
say(f"Logged {log}")
