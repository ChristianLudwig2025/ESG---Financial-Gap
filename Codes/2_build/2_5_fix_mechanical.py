"""
2_5_fix_mechanical.py

Fixes errors in the master Excel that have exactly one correct answer (no judgement needed),
writes a NEW master file with today's Stand and a change list. The source master is not
modified. Everything that needs the report or a decision stays for the coders (2_4 list).

Fixes (each change is one row in the change list):
  M1  category labels in the wrong case -> allowed label (e.g. "outcome" -> "Outcome")
  M2  numbers stored as text -> real numbers (e.g. "1.47" -> 1.47); value unchanged
  M3  "n.a" -> "n.a." (one spelling for "not available")
  M4  percent text that is a plain number -> share (e.g. "97,12%%" -> 0.9712)
  M5  weights in percent where the whole firm-year-plan group sums to 100 -> shares
  M6  column `index` (Eikon index at the start of the year) empty or different from the
      Eikon member list -> value from the member list
  M7  helper sheets that are not part of the master (pivot "Tabelle1") removed
  M8  one display format ("General") for all numbers in the numeric columns, so 1.1 no
      longer shows as "110%" in some cells or as a date in others; values unchanged
  M9  source_sheet "FY2025_MDAX" for MDAX 2025 rows coded directly in the master (2_1 needs it)
  M10 cells holding only a (non-breaking) space -> empty (applied first)

Reads:  Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<latest>.xlsx (sheet Ziele)
        Codes/1_data/raw/index_members/index_members_eikon.csv
Writes (only with --apply):
        Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<today>.xlsx
        Rohdaten_final/Aenderungen_<source Stand>_zu_<today>.xlsx

Run:    .venv/Scripts/python.exe Codes/2_build/2_5_fix_mechanical.py           (dry run)
        .venv/Scripts/python.exe Codes/2_build/2_5_fix_mechanical.py --apply
"""
import re
import sys
from datetime import date, datetime
from pathlib import Path

import openpyxl
import pandas as pd
from openpyxl.utils.datetime import to_excel

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

APPLY = "--apply" in sys.argv

# Allowed labels: same as ALLOWED in 2_4_validate_master.py (keep in sync).
ALLOWED = {
    "is_ESG": {"ESG", "Finanziell"},
    "goal_domain": {"E", "S", "G", "Accounting", "Market"},
    "goal_category": {"Input", "Output", "Outcome"},
    "is_quantitative": {"Quantitativ", "Qualitativ"},
    "is_STI_or_LTI": {"STI", "LTI"},
    "integration": {"Additiv", "Faktoriell", "Zu-/Abschlag"},
}
NUMERIC_COLS = ["achievement_pct", "achievement_indicator", "weight_pct", "target_value",
                "target_baseline_year", "target_horizon_year"]
NUMBER_TEXT = re.compile(r"-?\d+(\.\d+)?")
PERCENT_TEXT = re.compile(r"(\d+(?:,\d+)?)\s*%+")      # "97,12%%"; not ">100%"
WEIGHT_SUM_100_TOL = 0.5
HELPER_SHEETS = ["Tabelle1"]


def say(msg):
    print(msg, flush=True)


# ---- Read ------------------------------------------------------------------------------
masters = sorted(C.MASTER_DIR.glob(C.MASTER_GLOB))
assert masters, f"no master file in {C.MASTER_DIR}"
SRC = masters[-1]
src_stand = re.search(r"Stand_(\d{4}-\d{2}-\d{2})", SRC.name).group(1)
today = date.today().isoformat()
assert src_stand != today, f"source master already has today's Stand ({SRC.name})"
OUT = C.MASTER_DIR / SRC.name.replace(src_stand, today)
OUT_CHANGES = C.MASTER_DIR / f"Aenderungen_{src_stand}_zu_{today}.xlsx"

wb = openpyxl.load_workbook(SRC)
ws = wb["Ziele"]
header = [c.value for c in ws[1]]
col = {name: i + 1 for i, name in enumerate(header)}
for needed in list(ALLOWED) + NUMERIC_COLS + ["goal_id", "year", "firm", "isin", "index",
                                              "is_STI_or_LTI", "goal", "source_sheet"]:
    assert needed in col, f"column {needed} missing in {SRC.name}"
n_rows = ws.max_row - 1
say(f"Read {SRC.name}: sheet Ziele {n_rows} rows, {len(header)} columns; sheets {wb.sheetnames}")

members = pd.read_csv(C.DATA_RAW / "index_members" / "index_members_eikon.csv",
                      encoding="utf-8-sig")
assert not members.duplicated(["year", "isin"]).any(), "member list: ISIN twice in one year"
member_index = {(int(r["year"]), r["isin"]): r["index"] for _, r in members.iterrows()}
say(f"Read index_members_eikon.csv: {len(members)} rows")

changes = []


def val(r, name):
    return ws.cell(r, col[name]).value


def change(r, name, new, fix, reason):
    old = val(r, name)
    changes.append({"excel_row": r, "goal_id": val(r, "goal_id"), "year": val(r, "year"),
                    "firm": val(r, "firm"), "column": name, "alt": old, "neu": new,
                    "fix": fix, "grund": reason})
    ws.cell(r, col[name]).value = new


def as_number(s):
    x = float(s)
    return int(x) if x.is_integer() else x


rows = range(2, ws.max_row + 1)

# ---- M10 cells that hold only spaces (incl. non-breaking space) -> empty ---------------------
for name in header:
    for r in rows:
        v = val(r, name)
        if isinstance(v, str) and v != "" and v.replace("\xa0", " ").strip() == "":
            change(r, name, None, "M10", "Zelle enthielt nur ein (geschuetztes) Leerzeichen")

# ---- M1 labels in the wrong case ----------------------------------------------------------
for name, allowed in ALLOWED.items():
    by_lower = {a.lower(): a for a in allowed}
    for r in rows:
        v = val(r, name)
        if isinstance(v, str) and v not in allowed and v.strip().lower() in by_lower:
            change(r, name, by_lower[v.strip().lower()], "M1", "Schreibweise des erlaubten Werts")

# ---- M2-M4 numeric columns ------------------------------------------------------------------
for name in NUMERIC_COLS:
    for r in rows:
        v = val(r, name)
        if not isinstance(v, str):
            continue
        s = v.strip()
        if NUMBER_TEXT.fullmatch(s):
            change(r, name, as_number(s), "M2", "Zahl war als Text gespeichert")
        elif s.lower() == "n.a":
            change(r, name, "n.a.", "M3", "einheitliche Schreibweise n.a.")
        elif name == "achievement_pct" and PERCENT_TEXT.fullmatch(s):
            pct = float(PERCENT_TEXT.fullmatch(s).group(1).replace(",", "."))
            change(r, name, round(pct / 100, 6), "M4", "Prozenttext in Anteil umgerechnet")

# ---- M5 weights in percent (group sums to 100) ------------------------------------------------
groups = {}
for r in rows:
    w = val(r, "weight_pct")
    key = (val(r, "year"), val(r, "isin"), val(r, "is_STI_or_LTI"))
    groups.setdefault(key, []).append((r, w))
for key, items in groups.items():
    ws_num = [w for _, w in items if isinstance(w, (int, float))]
    if (ws_num and len(ws_num) == len(items) and all(w > 1 for w in ws_num)
            and abs(sum(ws_num) - 100) <= WEIGHT_SUM_100_TOL):
        for r, w in items:
            change(r, "weight_pct", round(w / 100, 6), "M5",
                   f"Gewicht in Prozent; Gruppe {key[0]}/{key[2]} summiert sich auf {sum(ws_num):g}")

# ---- M6 Eikon index column ----------------------------------------------------------------
for r in rows:
    y, isin, idx = val(r, "year"), val(r, "isin"), val(r, "index")
    if y is None or not isinstance(isin, str):
        continue
    eikon = member_index.get((int(y), isin.strip()))
    if eikon is not None and idx != eikon:
        change(r, "index", eikon, "M6", "Index zu Jahresbeginn laut Eikon-Mitgliederliste")

# ---- M9 source_sheet for rows entered directly in the master --------------------------------
# 2_1 needs source_sheet on every row. MDAX 2025 was coded directly in the master; its label
# "FY2025_MDAX" is already used by 2_1. Only rows that are MDAX 2025 by Eikon (after M6).
for r in rows:
    if (val(r, "goal") is not None and val(r, "source_sheet") in (None, "")
            and val(r, "year") == 2025 and val(r, "index") == "MDAX"):
        change(r, "source_sheet", "FY2025_MDAX", "M9", "MDAX 2025 direkt in der Masterdatei erhoben")

# ---- M8 one display format in the numeric columns ----------------------------------------------
# Some cells show 1.1 as "110%" or as a date ("1-Jan"); the stored value is the same kind
# of number in all of them. Format "General" shows the stored share everywhere. A value
# read back as a date is the Excel serial number behind a date format: restore it.
for name in NUMERIC_COLS:
    for r in rows:
        cell = ws.cell(r, col[name])
        v = cell.value
        if isinstance(v, datetime):
            change(r, name, as_number(str(round(to_excel(v), 6))), "M8",
                   f"Zahl war als Datum formatiert ({cell.number_format})")
            cell.number_format = "General"
        elif isinstance(v, (int, float)) and cell.number_format != "General":
            fmt = cell.number_format
            cell.number_format = "General"
            earlier = [c for c in changes if c["excel_row"] == r and c["column"] == name]
            if earlier:   # value already converted above (M2/M4/M5): note the format there
                earlier[0]["grund"] += f"; Anzeigeformat {fmt} -> General"
                continue
            changes.append({"excel_row": r, "goal_id": val(r, "goal_id"), "year": val(r, "year"),
                            "firm": val(r, "firm"), "column": name, "alt": f"Format {fmt}",
                            "neu": "Format General", "fix": "M8",
                            "grund": f"nur Anzeige vereinheitlicht, Wert {v} unveraendert"})
            cell.number_format = "General"

# ---- M7 helper sheets ---------------------------------------------------------------------
removed = [s for s in HELPER_SHEETS if s in wb.sheetnames]

# ---- Report and write ---------------------------------------------------------------------
ch = pd.DataFrame(changes)
assert not ch.duplicated(["excel_row", "column"]).any(), "one cell changed twice"
say(f"\nChanges: {len(ch)} cells in {ch['excel_row'].nunique() if len(ch) else 0} rows; "
    f"sheets to remove: {removed}")
if len(ch):
    say(ch.groupby(["fix", "column"]).size().to_string())

if not APPLY:
    say("\nDry run: nothing written. Run with --apply to write the new master.")
    sys.exit(0)

for s in removed:
    wb.remove(wb[s])
C.keep_review_notes(wb)                   # review notes (2_10) keep their size
wb.save(OUT)
with pd.ExcelWriter(OUT_CHANGES) as xw:
    ch.to_excel(xw, sheet_name="Aenderungen", index=False, freeze_panes=(1, 0))
    pd.DataFrame({"blatt_entfernt": removed}).to_excel(xw, sheet_name="Blaetter", index=False)

# ---- Verify: new file = old file except the listed cells -------------------------------------
old = pd.read_excel(SRC, sheet_name="Ziele", dtype=object)
new = pd.read_excel(OUT, sheet_name="Ziele", dtype=object)
assert old.shape == new.shape, "row or column count changed"
changed_cells = {(r - 2, c) for r, c in zip(ch["excel_row"], ch["column"])}
diff = 0
for c in old.columns:
    a, b = old[c], new[c]
    neq = ~((a == b) | (a.isna() & b.isna()))
    for i in neq[neq].index:
        if (i, c) not in changed_cells:
            diff += 1
assert diff == 0, f"{diff} cells changed that are not in the change list"
new_sheets = openpyxl.load_workbook(OUT, read_only=True).sheetnames
assert not set(removed) & set(new_sheets)

say(f"\nVerified: {new.shape[0]} rows unchanged in number; only the {len(ch)} listed cells differ.")
say(f"Wrote {OUT}")
say(f"Wrote {OUT_CHANGES}")
say(f"Source {SRC.name} left unchanged.")
