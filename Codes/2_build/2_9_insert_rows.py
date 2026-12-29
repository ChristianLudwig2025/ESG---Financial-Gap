"""
2_9_insert_rows.py

Inserts new target rows into the master directly below an existing row (the anchor), for example
further targets of a firm-year that so far has only one row. Every other row stays as it is, in
the same order and with the same formatting.

Insert list: CSV (sep ";", UTF-8) with columns after_goal_id; firm; reason; plus any master
             columns to fill (goal, is_ESG, ..., comments, source). Empty = empty cell; numbers
             with a decimal point. Rows with the same anchor are inserted in list order.
             The identifying columns (year, index, index_coded, firm, isin, coded_by,
             source_sheet) are copied from the anchor row unless the list gives them.
             New goal_ids: maximum goal_id + 1, + 2, ...

Safety (as in 2_7 and 2_8):
- dry run by default; --apply writes
- stops if the master is open in Excel (lock file ~$...)
- stops on formulas that could refer to cells (openpyxl does not shift references); formulas
  without references are kept
- copies the old version to Rohdaten_final/_alt/ before writing
- after writing: the file minus the new rows equals the old file, the new rows hold exactly the
  planned values, goal_id is unique, every hyperlink sits on the cell holding its address, the
  other sheets are unchanged (the comparison is self-tested on a planted one-cell difference)
- appends the new rows, with date and reason, to Rohdaten_final/Einfuegungen.csv

Reads:  latest Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<...>.xlsx (sheet Ziele); insert list
Writes: the same file, backup Rohdaten_final/_alt/<name>_vor_2_9_<timestamp>.xlsx;
        Rohdaten_final/Einfuegungen.csv (appended)
Run:    .venv/Scripts/python.exe Codes/2_build/2_9_insert_rows.py <inserts.csv> [--apply]
"""
import math
import re
import shutil
import sys
from copy import copy
from datetime import datetime
from pathlib import Path

import openpyxl
import pandas as pd
from openpyxl.styles import PatternFill

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

REVIEW_RGB = {rgb for rgb, _ in C.REVIEW_FILLS.values()}

APPLY = "--apply" in sys.argv
INSERTS = Path([a for a in sys.argv[1:] if not a.startswith("--")][0])
NUMERIC = {"goal_id", "year", "achievement_pct", "achievement_indicator", "weight_pct", "ESG_weight",
           "target_value", "target_baseline_year", "target_horizon_year", "has_baseline", "has_corridor"}
INTEGER = {"goal_id", "year", "target_baseline_year", "target_horizon_year", "has_baseline", "has_corridor"}
COPY_FROM_ANCHOR = ["year", "index", "index_coded", "firm", "isin", "coded_by", "source_sheet"]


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


def n_differences(a, b):
    """Number of cells whose normalized text differs between two frames of the same shape."""
    assert a.shape == b.shape, f"shape {a.shape} vs {b.shape}"
    return int((a.map(norm).to_numpy() != b.map(norm).to_numpy()).sum())


masters = sorted(C.MASTER_DIR.glob(C.MASTER_GLOB))
assert masters, f"no master file in {C.MASTER_DIR}"
MASTER = masters[-1]
locks = [p for p in C.MASTER_DIR.glob("~$*") if MASTER.name.endswith(p.name[2:])]
assert not locks, f"{MASTER.name} is open in Excel ({locks[0].name}): close it first"

z = pd.read_excel(MASTER, sheet_name="Ziele")
ins = pd.read_csv(INSERTS, sep=";", dtype=str, keep_default_na=False, encoding="utf-8-sig")
say(f"Read {MASTER.name}: {len(z)} rows; {INSERTS.name}: {len(ins)} new rows")
assert {"after_goal_id", "firm", "reason"} <= set(ins.columns), f"columns: {list(ins.columns)}"
fill_cols = [c for c in ins.columns if c not in ("after_goal_id", "reason")]
unknown = [c for c in fill_cols if c not in z.columns]
assert not unknown, f"unknown master columns in the insert list: {unknown}"
assert "goal_id" not in fill_cols, "goal_id is assigned by the script"
assert (ins["goal"].str.strip() != "").all() if "goal" in ins else False, "every new row needs a goal"

# ---- Anchors and planned rows ------------------------------------------------------------------
gid = pd.to_numeric(z["goal_id"], errors="coerce")
next_id = int(gid.max()) + 1
plan = []                                     # (anchor index in z, dict column -> value)
for e in ins.to_dict("records"):              # dicts keep column names with spaces
    hit = z.index[(gid == float(e["after_goal_id"])) & (z["firm"].astype(str) == e["firm"])]
    assert len(hit) == 1, f"anchor {e['after_goal_id']} / {e['firm']}: {len(hit)} rows (must be 1)"
    a = hit[0]
    row = {c: None for c in z.columns}
    for c in COPY_FROM_ANCHOR:
        v = z.at[a, c]
        row[c] = None if pd.isna(v) else (int(v) if c == "year" else v)
    for c in fill_cols:
        if e[c] != "" or c not in COPY_FROM_ANCHOR:
            row[c] = typed(c, e[c])
    row["goal_id"] = next_id
    next_id += 1
    plan.append((a, row, e["reason"]))
by_anchor = {}
for a, row, _ in plan:
    by_anchor.setdefault(a, []).append(row)

pd.set_option("display.width", 220, "display.max_colwidth", 45)
show = pd.DataFrame([{"below_excel_row": a + 2, "after_goal_id": int(gid[a]), "new_goal_id": r["goal_id"],
                      "firm": str(r["firm"])[:25], "year": r["year"], "goal": str(r["goal"])[:40],
                      "is_STI_or_LTI": r.get("is_STI_or_LTI"), "weight_pct": r.get("weight_pct"),
                      "achievement_pct": r.get("achievement_pct")} for a, r, _ in plan])
say(show.to_string(index=False))
if not APPLY:
    say("\nDry run: nothing written. Run again with --apply.")
    sys.exit(0)

# ---- Backup, insert, save ----------------------------------------------------------------------
stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
backup = C.MASTER_DIR / "_alt" / f"{MASTER.stem}_vor_2_9_{stamp}.xlsx"
backup.parent.mkdir(exist_ok=True)
shutil.copy2(MASTER, backup)
say(f"\nBackup: {backup}")

wb = openpyxl.load_workbook(MASTER)
ws = wb["Ziele"]
formulas = []
for sh in wb.worksheets:
    for r_ in sh.iter_rows():
        for c in r_:
            if isinstance(c.value, str) and c.value.startswith("="):
                assert not re.search(r"[A-Za-z]\$?\d|[!:]", c.value), \
                    f"formula with a cell reference in {sh.title}!{c.coordinate}: {c.value}"
                formulas.append((sh.title, c.row, c.column, c.value))
for r_ in ws.iter_rows(min_row=2):            # openpyxl would write a link's address into an empty cell
    for c in r_:
        if c.hyperlink:
            assert not pd.isna(z.iat[c.row - 2, c.column - 1]), \
                f"hyperlink on an empty cell {c.coordinate}: run 2_7's link repair first"
if ws.freeze_panes:
    assert int("".join(ch for ch in ws.freeze_panes if ch.isdigit())) <= 2, "frozen pane below the header"
header = [c.value for c in ws[1]]
assert header == list(z.columns), "sheet header differs from the data read"
n_links_before = sum(1 for r_ in ws.iter_rows() for c in r_ if c.hyperlink)

for a in sorted(by_anchor, reverse=True):     # bottom up, so the row numbers above stay valid
    r = a + 2
    assert norm(ws.cell(r, header.index("goal_id") + 1).value) == norm(z.at[a, "goal_id"]), \
        f"Excel row {r} is not the anchor"
    rows = by_anchor[a]
    ws.insert_rows(r + 1, len(rows))
    for j, row in enumerate(rows, start=1):
        for ci, name in enumerate(header, start=1):
            src, dst = ws.cell(r, ci), ws.cell(r + j, ci)
            if src.has_style:                 # same look as the anchor row
                dst._style = copy(src._style)
                if src.fill.fill_type and src.fill.fgColor.rgb in REVIEW_RGB:
                    dst.fill = PatternFill(fill_type=None)   # but not its review mark (2_10)
            dst.value = row[name]
for r_ in ws.iter_rows():                     # links move with their cells (insert_rows leaves .ref)
    for c in r_:
        if c.hyperlink:
            c.hyperlink.ref = c.coordinate
if ws.auto_filter.ref:
    first, last = ws.auto_filter.ref.split(":")
    col = "".join(ch for ch in last if ch.isalpha())
    ws.auto_filter.ref = f"{first}:{col}{ws.max_row}"
C.keep_review_notes(wb)                   # review notes (2_10) keep their size
wb.save(MASTER)

# ---- Verify ------------------------------------------------------------------------------------
z_new = pd.read_excel(MASTER, sheet_name="Ziele")
n_new = len(plan)
assert len(z_new) == len(z) + n_new, f"rows {len(z_new)}, expected {len(z) + n_new}"
# expected frame: old rows with the new rows placed below their anchors
parts, prev = [], 0
for a in sorted(by_anchor):
    parts.append(z.iloc[prev:a + 1])
    parts.append(pd.DataFrame(by_anchor[a], columns=z.columns))
    prev = a + 1
parts.append(z.iloc[prev:])
expected = pd.concat(parts, ignore_index=True).astype(object)


def new_row_number(r_old):
    """Excel row of an old row after the insertions above it."""
    return r_old + sum(len(v) for a, v in by_anchor.items() if a + 2 < r_old)


wb_new = openpyxl.load_workbook(MASTER)
for sheet, r, c, f in formulas:               # formulas read as empty until Excel recomputes them
    r_new = new_row_number(r) if sheet == "Ziele" else r
    assert wb_new[sheet].cell(r_new, c).value == f, f"formula {sheet} row {r} not kept"
    if sheet == "Ziele":
        expected.iat[r_new - 2, c - 1] = z_new.iat[r_new - 2, c - 1]
        say(f"   formula {sheet}!{openpyxl.utils.get_column_letter(c)}{r} -> row {r_new}: {f}")
z_cmp = z_new.astype(object)
nd = n_differences(z_cmp, expected)
assert nd == 0, f"{nd} cells differ from the old file plus the planned rows"
planted = expected.copy()                      # self-test: the comparison must see a one-cell change
planted.iat[0, list(z.columns).index("goal")] = "PLANTED DIFFERENCE"
assert n_differences(z_cmp, planted) == 1, "self-test failed: comparison misses a planted difference"
ids = pd.to_numeric(z_new["goal_id"], errors="coerce").dropna()
assert ids.duplicated().sum() == gid.dropna().duplicated().sum(), "new duplicate goal_id after the insert"
n_links = 0
for r_ in wb_new["Ziele"].iter_rows(min_row=2):
    for c in r_:
        if c.hyperlink:
            n_links += 1
            v, t = z_new.iat[c.row - 2, c.column - 1], str(c.hyperlink.target)
            assert not pd.isna(v), f"hyperlink on an empty cell {c.coordinate}"
            assert str(v).strip() == t.strip() or str(v).rsplit("/", 1)[-1] == t.rsplit("/", 1)[-1], \
                f"hyperlink {c.coordinate} points to {t}, cell text is {v}"
assert n_links == n_links_before, f"hyperlinks {n_links_before} -> {n_links}"
for sheet in ["Firmenjahre", "Legende"]:
    pd.testing.assert_frame_equal(pd.read_excel(backup, sheet_name=sheet).astype(str),
                                  pd.read_excel(MASTER, sheet_name=sheet).astype(str))
say(f"Check passed: old rows unchanged and in order, {n_new} new rows as planned, goal_id unique, "
    f"{len(formulas)} formula(s) kept, {n_links} hyperlinks on their own cells, other sheets unchanged.")

# ---- Log ---------------------------------------------------------------------------------------
LOG = C.MASTER_DIR / "Einfuegungen.csv"
log = pd.DataFrame([{"eingefuegt_am": stamp, "datei": MASTER.name, "after_goal_id": int(gid[a]),
                     "grund": reason, **row} for a, row, reason in plan])
new_log = not LOG.exists()                    # BOM (for Excel) only when the file is created
log.to_csv(LOG, mode="a", header=new_log, index=False, sep=";", encoding="utf-8-sig" if new_log else "utf-8")
say(f"\nInserted {n_new} rows into {MASTER.name}: {len(z)} -> {len(z_new)} rows")
say(f"Wrote  {MASTER}")
say(f"Logged {LOG}")
