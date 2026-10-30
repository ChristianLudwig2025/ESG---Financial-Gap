"""
2_2_build_master_file.py
========================
Writes ONE Excel file with all hand-coded targets FY2023-FY2025, so the coders correct and
extend a single file instead of four sheets in two workbooks.

Reads:  1_data/processed/targets_panel.parquet          (from 2_1)
        7_output/checks/korrekturliste.xlsx              (from 2_1)
        1_data/raw/index_members/index_members_eikon.csv (from 2_0)
Writes: <project folder>/Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<date>.xlsx
          sheet "Ziele"        one row per target; firm rows without targets; placeholder
                               rows for members still to be coded (incl. all of MDAX 2025)
          sheet "Firmenjahre"  every index member per year with its status
          sheet "Legende"      what each column means
Check:  target rows equal the panel's; every member of every index-year has a status;
        50 MDAX 2025 placeholder rows.

Values are written as coded (not cleaned), so the coders see what they typed. The cleaning
stays in 2_1. Spelling unifications of 2_1 (e.g. 'Qunatitativ') ARE applied, as they are
unambiguous. Licensed Refinitiv variables (revenue, leverage, scores) are NOT in this file.
"""
import sys
from datetime import date
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as cfg  # noqa: E402

STAND = date.today().isoformat()
OUT_DIR = cfg.REPO.parent / "Rohdaten_final"
OUT = OUT_DIR / f"ESG_Ziele_Panel_2023-2025_Stand_{STAND}.xlsx"
# Never overwrite: once the coders correct this file, it is the new master and a rerun
# must not destroy their work. Delete or rename the file by hand to rebuild it.
if OUT.exists():
    print(f"{OUT.name} exists already; not overwritten (the coders may be editing it).")
    raise SystemExit(0)
COVERED = {"FY2023": ["DAX", "MDAX", "SDAX"], "FY2024": ["DAX", "MDAX", "SDAX"],
           "FY2025_SDAX": ["SDAX"], "FY2025_DAX": ["DAX"], "FY2025_MDAX": ["MDAX"]}
CODER = {"FY2023": "Bennet", "FY2024": "Christian (SSRN)", "FY2025_SDAX": "Bennet",
         "FY2025_DAX": "Simon", "FY2025_MDAX": "offen"}

panel = pd.read_parquet(cfg.DATA_PROCESSED / "targets_panel.parquet")
issues = pd.read_excel(cfg.OUTPUT / "checks" / "korrekturliste.xlsx", sheet_name="Korrekturen")
members = pd.read_csv(cfg.DATA_RAW / "index_members" / "index_members_eikon.csv", encoding="utf-8-sig")
n_targets_panel = int((~panel["no_targets_disclosed"]).sum())

# ---- review column: row-level problems by (sheet, excel_row), firm-level by (sheet, firm) ----
row_iss = issues[issues["column"] != "index"]
firm_iss = issues[issues["column"] == "index"]
row_txt = (row_iss.assign(t=row_iss["problem"] + " [" + row_iss["value"].astype(str) + "]")
           .groupby(["sheet", "excel_row"])["t"].agg("; ".join))
firm_txt = (firm_iss.assign(t=firm_iss["problem"] + " [" + firm_iss["value"].astype(str) + "]")
            .groupby(["sheet", "firm"])["t"].agg("; ".join))
r = panel.set_index(["sheet", "excel_row"]).index.map(lambda k: row_txt.get(k, ""))
f = panel.set_index(["sheet", "firm"]).index.map(lambda k: firm_txt.get(k, ""))
panel["review"] = [("; ".join(x for x in (a, b) if x)) for a, b in zip(r, f)]
nd = panel["no_targets_disclosed"]
panel.loc[nd, "review"] = panel.loc[nd, "review"].where(panel.loc[nd, "review"] == "",
                                                        panel.loc[nd, "review"] + "; ")
panel.loc[nd, "review"] += "keine Ziele offengelegt: bitte bestaetigen"
panel.loc[nd, "goal"] = cfg.NO_TARGETS     # convention of the master file (config.NO_TARGETS)
fy24 = panel["sheet"] == "FY2024"
panel.loc[fy24 & panel["index_member"].isna(), "review"] += \
    "; Stichprobe 2024 offen (SSRN-Stichtag Anfang 2025)"

# ---- placeholder rows: members with no row at all, and all of MDAX 2025 --------------
present = panel.dropna(subset=["isin"]).groupby("year")["isin"].agg(set)
ph = []
for sheet, idxs in COVERED.items():
    year = 2023 if sheet == "FY2023" else 2024 if sheet == "FY2024" else 2025
    for idx in idxs:
        mem = members[(members["year"] == year) & (members["index"] == idx)]
        for _, m in mem.iterrows():
            if m["isin"] in present.get(year, set()):
                continue
            ph.append({"sheet": sheet, "coder": CODER[sheet], "year": year, "isin": m["isin"],
                       "firm": m["name_common"], "index_member": idx,
                       "review": "NOCH ZU ERHEBEN: Mitglied zu Jahresbeginn, bisher keine Zeile"})
ph = pd.DataFrame(ph)

# ---- assemble sheet "Ziele" ------------------------------------------------------------
cols = ["year", "index_member", "index_coded", "firm", "isin", "goal", "is_ESG", "goal_domain",
        "goal_type", "goal_category", "is_quantitative", "achievement_pct", "achievement_indicator",
        "is_STI_or_LTI", "integration", "weight_pct", "Anteil am Finanziell / ESG",
        "Gesamt-Gewichtung", "ESG_weight", "benchmark_type", "has_baseline", "has_corridor",
        "target_value", "target_unit", "target_baseline_year", "target_horizon_year",
        "co2_target_preexisting", "comments", "source", "review", "coder", "sheet", "excel_row",
        "goal_id"]
ziele = pd.concat([panel, ph], ignore_index=True)


def as_cell(v):
    """The panel stores raw values as text; write numbers back as numbers, keep text as text."""
    if pd.isna(v):
        return None
    try:
        return float(str(v).replace(",", ".")) if str(v).strip() not in ("",) else None
    except ValueError:
        return str(v)


for c in ["achievement_pct", "achievement_indicator", "weight_pct", "target_value",
          "target_baseline_year", "target_horizon_year", "co2_target_preexisting", "has_baseline",
          "has_corridor", "Anteil am Finanziell / ESG", "Gesamt-Gewichtung", "ESG_weight", "goal_id"]:
    if c in ziele.columns:
        ziele[c] = ziele[c].map(as_cell).astype(object)
ziele = ziele.rename(columns={"goal_id": "goal_id_source"})
ziele["index"] = ziele["index_member"]
ziele = ziele.sort_values(["year", "index_member", "firm", "sheet", "excel_row"],
                          na_position="last").reset_index(drop=True)
ziele.insert(0, "goal_id", range(1, len(ziele) + 1))
out_cols = ["goal_id"] + [c for c in cols if c not in ("goal_id",)] + ["goal_id_source"]
out_cols = [c for c in out_cols if c in ziele.columns]
ziele = ziele[out_cols].rename(columns={"index_member": "index", "sheet": "source_sheet",
                                        "excel_row": "source_row", "coder": "coded_by"})

# ---- sheet "Firmenjahre": status of every member per covered index-year -------------
status_rows = []
for sheet, idxs in COVERED.items():
    year = 2023 if sheet == "FY2023" else 2024 if sheet == "FY2024" else 2025
    sub = panel[panel["sheet"] == sheet]
    sub_year = panel[panel["year"] == year]   # a member may sit in another sheet of the year
    for idx in idxs:
        for _, m in members[(members["year"] == year) & (members["index"] == idx)].iterrows():
            rows = sub_year[sub_year["isin"] == m["isin"]]
            if rows.empty:
                st = "noch zu erheben"
            elif rows["no_targets_disclosed"].all():
                st = "keine Ziele offengelegt"
            else:
                st = f"{int((~rows['no_targets_disclosed']).sum())} Ziele erhoben"
            status_rows.append({"year": year, "index": idx, "firm": m["name_common"],
                                "isin": m["isin"], "status": st, "coded_by": CODER[sheet]})
    # coded firms that were no member of a covered index
    nonm = sub[sub["index_member"].isna() | ~sub["index_member"].isin(idxs)].drop_duplicates("firm")
    for _, x in nonm.iterrows():
        status_rows.append({"year": year, "index": x["index_member"] if pd.notna(x["index_member"]) else "kein Mitglied",
                            "firm": x["firm"], "isin": x["isin"],
                            "status": f"erhoben, aber nicht Mitglied von {'/'.join(idxs)} zu Jahresbeginn",
                            "coded_by": CODER[sheet]})
firmenjahre = pd.DataFrame(status_rows).sort_values(["year", "index", "firm"]).reset_index(drop=True)

LEGENDE = [
    ("goal_id", "neue, eindeutige laufende Nummer ueber die ganze Datei"),
    ("year", "Berichtsjahr (Beginn des Geschaeftsjahres), Codebook_EN"),
    ("index", "Index zu Jahresbeginn laut Eikon-Mitgliederliste (DAX/MDAX/SDAX); massgeblich"),
    ("index_coded", "von den Hiwis codierter Index; Abweichungen stehen in 'review'"),
    ("isin", "ISIN aus der Eikon-Mitgliederliste; Schluessel ueber die Jahre"),
    ("goal ... source", "wie in Codebook_EN definiert; Werte wie codiert"),
    ("Anteil am Finanziell / ESG, Gesamt-Gewichtung, ESG_weight", "Gewichtungsspalten nur in FY2024"),
    ("review", "offene Punkte zu dieser Zeile; nach Korrektur bitte leeren"),
    ("coded_by, source_sheet, source_row, goal_id_source", "Herkunft: wer, welches Blatt, welche Excel-Zeile, alte goal_id"),
    ("Zeilen ohne goal", "Firmenjahr ohne offengelegte Ziele (bitte bestaetigen) oder Platzhalter 'NOCH ZU ERHEBEN'"),
]
legende = pd.DataFrame(LEGENDE, columns=["Spalte", "Bedeutung"])

# ---- checks ---------------------------------------------------------------------------
n_targets_out = int((ziele["goal"].notna() & (ziele["goal"] != cfg.NO_TARGETS)).sum())
assert n_targets_out == n_targets_panel, f"{n_targets_out} target rows, panel has {n_targets_panel}"
n_mdax25 = int((ziele["source_sheet"] == "FY2025_MDAX").sum())
n_mdax25_status = int(((firmenjahre["year"] == 2025) & (firmenjahre["index"] == "MDAX")
                       & ~firmenjahre["status"].str.startswith("erhoben, aber")).sum())
assert n_mdax25_status == 50, f"{n_mdax25_status} MDAX 2025 members with a status, expected 50"
SIZE = {"DAX": 40, "MDAX": 50, "SDAX": 70}
exp_status = sum(SIZE[x] for idxs in COVERED.values() for x in idxs)
n_member_status = int((~firmenjahre["status"].str.startswith("erhoben, aber")).sum())
assert n_member_status == exp_status, f"{n_member_status} member statuses, expected {exp_status}"

OUT_DIR.mkdir(parents=True, exist_ok=True)
with pd.ExcelWriter(OUT) as xw:
    ziele.to_excel(xw, sheet_name="Ziele", index=False, freeze_panes=(1, 6))
    firmenjahre.to_excel(xw, sheet_name="Firmenjahre", index=False, freeze_panes=(1, 0))
    legende.to_excel(xw, sheet_name="Legende", index=False)
assert OUT.stat().st_size > 0

# ---- run report -----------------------------------------------------------------------
print(f"Wrote {OUT}")
print(f"  Ziele: {len(ziele)} rows = {n_targets_out} targets + "
      f"{int(panel['no_targets_disclosed'].sum())} firm rows without targets + {len(ph)} placeholders "
      f"(of which MDAX 2025: {n_mdax25})")
print(f"  rows with an open review note: {int((ziele['review'].fillna('') != '').sum())}")
print("  Firmenjahre status counts:")
cls = firmenjahre["status"].map(lambda s: "Ziele erhoben" if s.endswith("Ziele erhoben") else
                                 "keine Ziele" if s.startswith("keine") else
                                 "noch zu erheben" if s.startswith("noch") else "nicht Mitglied")
print(pd.crosstab([firmenjahre["year"], firmenjahre["index"]], cls).to_string())
