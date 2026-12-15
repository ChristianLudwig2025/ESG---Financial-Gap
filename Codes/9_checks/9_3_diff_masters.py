"""
9_3_diff_masters.py

Which rows of one year changed between two master stands? goal_id is not stable across
stands (renumbered when rows were inserted), so rows are matched by content: firm, plan and
goal text first, then by row order within the firm. Numbers stored as text and as numbers
count as equal ("1.1" = 1.1), as do "n.a" and "n.a.", and blank vs empty, so only real
content changes are listed. The column `review` is ignored (it is a to-do note).

Run:    .venv/Scripts/python.exe Codes/9_checks/9_3_diff_masters.py OLD_STAND NEW_STAND YEAR
        e.g. 2026-10-30 2026-12-13 2024
Reads:  Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<OLD|NEW>.xlsx (sheet Ziele)
Writes: Rohdaten_final/Diff_FY<YEAR>_<OLD>_zu_<NEW>.xlsx
        (sheets Geaendert = one row per changed cell, Entfernt, Neu, Zusammenfassung)
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

OLD_STAND, NEW_STAND, YEAR = sys.argv[1], sys.argv[2], int(sys.argv[3])
IGNORE = {"review"}
ID_COLS = ["goal_id", "year", "index", "firm", "goal", "is_STI_or_LTI", "coded_by"]


def path(stand):
    p = C.MASTER_DIR / f"ESG_Ziele_Panel_2023-2025_Stand_{stand}.xlsx"
    assert p.exists(), f"missing {p}"
    return p


def norm(v):
    """Comparable form: numbers as rounded floats, n.a. spellings and blanks unified."""
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return None
    if isinstance(v, str):
        s = v.replace("\xa0", " ").strip()
        if s == "":
            return None
        if s.lower() in {"n.a", "n.a."}:
            return "n.a."
        try:
            return round(float(s), 9)
        except ValueError:
            return s
    if isinstance(v, (int, float)):
        return round(float(v), 9)
    return v


old = pd.read_excel(path(OLD_STAND), sheet_name="Ziele", dtype=object)
new = pd.read_excel(path(NEW_STAND), sheet_name="Ziele", dtype=object)
print(f"Read old {OLD_STAND}: {len(old)} rows; new {NEW_STAND}: {len(new)} rows")
o = old[pd.to_numeric(old["year"]) == YEAR].copy()
n = new[pd.to_numeric(new["year"]) == YEAR].copy()
for d in (o, n):
    d["goal_id"] = pd.to_numeric(d["goal_id"])
    d["excel_row"] = d.index + 2
print(f"Year {YEAR}: old {len(o)} rows, new {len(n)} rows")
for name, d in (("old", o), ("new", n)):
    dup = d["goal_id"].dropna().duplicated().sum()
    assert dup == 0, f"{name}: goal_id not unique in {YEAR} ({dup})"
print(f"  rows without goal_id: old {o['goal_id'].isna().sum()}, new {n['goal_id'].isna().sum()}")

# goal_id is NOT stable across stands (renumbered when rows were inserted above), so rows are
# matched by content: (1) same firm, plan and goal text, k-th occurrence; (2) what is left
# within the same firm-year, in row order. Unmatched rows are removed / new.
def firm_key(d):
    return d["isin"].where(d["isin"].notna(), d["firm"]).astype(str).str.strip()


def goal_key(d):
    return d["goal"].astype(str).str.strip().str.lower().str.replace(r"\s+", " ", regex=True)


for d in (o, n):
    d["fk"], d["gk"] = firm_key(d), goal_key(d)
    d["plan"] = d["is_STI_or_LTI"].astype(str).str.strip().str.upper()
    d["occ"] = d.groupby(["fk", "plan", "gk"]).cumcount()
    d["rid"] = d.index   # row id ("index" is a data column, so not reset_index)

m1 = o.merge(n, on=["fk", "plan", "gk", "occ"], suffixes=("_o", "_n"))
pairs = list(zip(m1["rid_o"], m1["rid_n"], ["Zieltext gleich"] * len(m1)))
left_o = o[~o.index.isin(m1["rid_o"])].copy()
left_n = n[~n.index.isin(m1["rid_n"])].copy()
for d in (left_o, left_n):
    d["pos"] = d.groupby("fk").cumcount()
m2 = left_o.merge(left_n, on=["fk", "pos"], suffixes=("_o", "_n"))
pairs += list(zip(m2["rid_o"], m2["rid_n"], ["Reihenfolge in der Firma"] * len(m2)))
matched_o = {p[0] for p in pairs}
matched_n = {p[1] for p in pairs}
assert len(matched_o) == len(pairs) and len(matched_n) == len(pairs), "a row matched twice"
removed = o[~o.index.isin(matched_o)]
added = n[~n.index.isin(matched_n)]
print(f"  matched by goal text: {len(m1)}, by order within firm: {len(m2)}")

cols = [c for c in old.columns if c in new.columns and c not in IGNORE
        and c not in {"goal_id", "goal_id_source", "source_row"}]   # ids/row refs: bookkeeping
changes = []
for io, i_n, how in pairs:
    a, b = o.loc[io], n.loc[i_n]
    for c in cols:
        if norm(a[c]) != norm(b[c]):
            changes.append({"excel_row_alt": a["excel_row"], "excel_row_neu": b["excel_row"],
                            "firm": b["firm"], "goal": b["goal"], "is_STI_or_LTI": b["is_STI_or_LTI"],
                            "zuordnung": how, "spalte": c, "alt": a[c], "neu": b[c]})
ch = pd.DataFrame(changes)


def counts(d):
    g = d["goal"].astype(str).str.strip()
    is_goal = d["goal"].notna() & (g.str.lower() != "keine ziele offengelegt")
    pct = d["achievement_pct"].map(norm)
    has_pct = pct.map(lambda x: isinstance(x, float))
    return int(is_goal.sum()), int((is_goal & has_pct).sum())


summary = pd.DataFrame([
    {"was": f"Ziele {YEAR}", "alt": counts(o)[0], "neu": counts(n)[0]},
    {"was": "davon mit numerischer Erreichung", "alt": counts(o)[1], "neu": counts(n)[1]},
    {"was": "Zeilen entfernt", "alt": len(removed), "neu": ""},
    {"was": "Zeilen neu", "alt": "", "neu": len(added)},
    {"was": "geaenderte Zellen", "alt": "", "neu": len(ch)},
    {"was": "Zeilen mit Aenderungen", "alt": "", "neu": ch["excel_row_neu"].nunique() if len(ch) else 0},
])
print("\n" + summary.to_string(index=False))
if len(ch):
    print("\nChanged cells per column:")
    print(ch["spalte"].value_counts().to_string())
    print("\nChanged rows per firm:")
    print(ch.groupby("firm")["excel_row_neu"].nunique().sort_values(ascending=False).to_string())
    print("\nAll changed cells:")
    pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 45)
    print(ch[["firm", "goal", "is_STI_or_LTI", "spalte", "alt", "neu", "zuordnung"]].to_string(index=False))
print("\nRemoved rows:")
print(removed[ID_COLS + ["achievement_pct"]].to_string(index=False) if len(removed) else "  none")
print("\nNew rows:")
print(added[ID_COLS + ["achievement_pct"]].to_string(index=False) if len(added) else "  none")

OUT = C.MASTER_DIR / f"Diff_FY{YEAR}_{OLD_STAND}_zu_{NEW_STAND}.xlsx"
with pd.ExcelWriter(OUT) as xw:
    summary.to_excel(xw, sheet_name="Zusammenfassung", index=False)
    ch.to_excel(xw, sheet_name="Geaendert", index=False, freeze_panes=(1, 0))
    helper = ["fk", "gk", "plan", "occ", "rid"]
    removed.drop(columns=helper).to_excel(xw, sheet_name="Entfernt", index=False)
    added.drop(columns=helper).to_excel(xw, sheet_name="Neu", index=False)
print(f"\nWrote {OUT}")
