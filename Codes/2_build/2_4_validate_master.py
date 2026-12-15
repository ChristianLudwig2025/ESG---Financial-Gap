"""
2_4_validate_master.py
======================
Checks every row of the master Excel (the file the coders correct) against the codebook
(Codebook_EN v1.0, sections 4-6) and the Eikon member lists, and writes a check list for
the coders. The master file itself is NOT changed: the coders may be editing it.

Rules (catalogue in RULES below, also written to the sheet "Regeln"):
  structure      goal_id, year, ISIN
  sample/index   firm a member at the start of the year, index = Eikon index, members
                 without rows, placeholders, firm-years without targets
  required       categorical fields of every target row filled
  values         allowed categories (spelling variants flagged), numbers where numbers
                 belong, achievement and weight ranges, plausible years
  consistency    achievement_indicator = 1 exactly if achievement_pct >= 100 % (codebook
                 4/6.3), domain vs ESG/financial, goal_type vs ESG/financial, weights sum
                 to 100 % per firm-year and STI/LTI (codebook 6.3), duplicates, the strict
                 is_quantitative rule (codebook 5.3), same target coded differently
                 across years
Severity: "Fehler" (must be corrected), "Pruefen" (check against the report), "Entscheidung"
(depends on an open decision of PROJECT_PLAN phase 0; listed, not to be changed yet).

Every run first plants one defect per rule into a copy of the data and stops unless each
rule finds its planted defect (a check that cannot fail proves nothing).

Run:    .venv/Scripts/python.exe Codes/2_build/2_4_validate_master.py [--strict]
        --strict: exit code 1 if any "Fehler" is left (criterion for the data freeze, 1.9)
Reads:  <project>/Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<latest>.xlsx (sheet Ziele)
        Codes/1_data/raw/index_members/index_members_eikon.csv
Writes: <project>/Rohdaten_final/Pruefliste_<master Stand>_geprueft_<today>.xlsx
          "Funde"      one row per finding (goal_id, firm, year, column, value, rule, hint)
          "Je Zeile"   one row per master row with findings: suggested text for `review`
          "Uebersicht" findings per rule and year
          "Regeln"     the rule catalogue
        Codes/7_output/checks/2_4_validate_log.txt
"""
import re
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

STRICT = "--strict" in sys.argv
YEARS = {2023, 2024, 2025}
INDEX_SIZE = {"DAX": 40, "MDAX": 50, "SDAX": 70}

# ---- Thresholds (fixed before the first run; reasons in the comments) ---------------
ACH_MAX_PLAUSIBLE = 2.5   # shares; bonus caps are mostly 150-250 %; above: check the report
WEIGHT_SUM_TOL = 0.02     # weights per firm-year and plan may round (e.g. 3 x 33 %)
YEAR_MIN, YEAR_MAX = 2000, 2050   # baseline / horizon years outside: typo or not a year

# ---- Allowed values: the labels used in the data (German, as in FY2024). The codebook's
# English codes map to them: additive = Additiv, multiplier/modifier = Faktoriell /
# Zu-/Abschlag. "Keine" and "Multiplikativ" wait for decision 0.2 (integration for
# financial targets, labels).
ALLOWED = {
    "is_ESG": {"ESG", "Finanziell"},
    "goal_domain": {"E", "S", "G", "Accounting", "Market"},
    "goal_category": {"Input", "Output", "Outcome"},
    "is_quantitative": {"Quantitativ", "Qualitativ"},
    "is_STI_or_LTI": {"STI", "LTI"},
    "integration": {"Additiv", "Faktoriell", "Zu-/Abschlag"},
    "benchmark_type": {"absolute", "relative", "mixed", "none"},
}
DECISION_VALUES = {"integration": {"Keine", "Multiplikativ"},
                   "goal_domain": {"E,S,G", "E,G,S", "E,S", "S,G", "E,G"}}
# goal_type: controlled vocabulary = the labels in use; known misspellings are errors.
GOAL_TYPE_TYPOS = {"Ergbenis": "Ergebnis", "CO2 Reduktion": "CO2-Reduktion"}
FIN_GOAL_TYPE = "Ergebnis"
NA_MARKERS = {"n.a", "n.a.", "na", "n/a", "nicht offengelegt"}
REQUIRED = ["is_ESG", "goal_domain", "goal_type", "goal_category", "is_quantitative",
            "is_STI_or_LTI"]
CODEBOOK_YEARS = {2023, 2025}   # coded under Codebook v1.0 (benchmark_type etc. exist)

RULES = [  # id, severity, what it checks (German: the coders read this sheet)
    ("S01", "Fehler", "goal_id fehlt oder ist doppelt"),
    ("S02", "Fehler", "year ist nicht 2023, 2024 oder 2025"),
    ("S03", "Fehler", "ISIN fehlt oder hat kein gueltiges Format (2 Buchstaben + 10 Zeichen)"),
    ("I01", "Fehler", "Firma war zu Jahresbeginn in keinem der drei Indizes (Eikon): Zeile gehoert nicht in die Stichprobe"),
    ("I02", "Fehler", "Spalte index weicht vom Index zu Jahresbeginn laut Eikon ab"),
    ("I03", "Pruefen", "index_coded (von Hiwis codiert) weicht vom Index laut Eikon ab; massgeblich ist Eikon"),
    ("I04", "Fehler", "Indexmitglied zu Jahresbeginn ohne jede Zeile in diesem Jahr: Firmenjahr fehlt"),
    ("I05", "Fehler", "Platzhalter: Firmenjahr noch zu erheben (goal leer)"),
    ("I06", "Pruefen", "Firmenjahr ohne offengelegte Ziele: im Verguetungsbericht bestaetigen"),
    ("I07", "Fehler", "Firmenjahr hat sowohl 'keine Ziele offengelegt' als auch Zielzeilen"),
    ("P01", "Fehler", "Pflichtfeld leer"),
    ("W01", "Fehler", "Wert nicht erlaubt (Schreibvariante oder Tippfehler)"),
    ("W02", "Entscheidung", "Wert haengt von offener Codebook-Entscheidung ab (Phase 0.2)"),
    ("W03", "Fehler", "Text statt Zahl in Zahlenspalte (z. B. 'Review', '>100%'); n.a. ist erlaubt"),
    ("W04", "Fehler", "achievement_pct negativ"),
    ("W05", "Pruefen", f"achievement_pct ueber {ACH_MAX_PLAUSIBLE:.0%}: Wert im Bericht pruefen"),
    ("W06", "Fehler", "weight_pct ausserhalb 0 bis 1 (Anteil, nicht Prozent)"),
    ("W07", "Fehler", f"Jahresangabe (Basis-/Zieljahr) keine Jahreszahl zwischen {YEAR_MIN} und {YEAR_MAX}"),
    ("W08", "Fehler", "achievement_indicator nicht 0, 1 oder n.a."),
    ("K01", "Fehler", "achievement_indicator passt nicht zu achievement_pct (1 genau dann, wenn >= 100 %)"),
    ("K02", "Pruefen", "nur eines von achievement_pct und achievement_indicator angegeben"),
    ("K03", "Fehler", "goal_domain passt nicht zu is_ESG (E/S/G nur bei ESG, Accounting/Market nur bei Finanziell)"),
    ("K04", "Fehler", "goal_type passt nicht zu is_ESG ('Ergebnis' nur bei Finanziell)"),
    ("K05", "Pruefen", "Gewichte je Firma, Jahr und STI/LTI summieren sich nicht auf 100 %"),
    ("K06", "Pruefen", "doppelte Zeile: gleiches Ziel, gleiche Firma, gleiches Jahr und gleicher Plan (bei LTI-Tranchen ok, dann in comments vermerken)"),
    ("K07", "Entscheidung", "strenge Regel (Codebook 5.3): Quantitativ, aber Erreichung nicht berichtet oder kein numerischer Benchmark"),
    ("K08", "Pruefen", "Qualitativ, aber absoluter/relativer Benchmark codiert"),
    ("K09", "Pruefen", "Finanzielles Ziel als Qualitativ codiert"),
    ("K10", "Pruefen", "has_baseline = 1, aber kein target_baseline_year"),
    ("K11", "Pruefen", "gleiches Ziel derselben Firma in einem anderen Jahr anders klassifiziert"),
    ("K12", "Pruefen", "Basisjahr nach dem Berichtsjahr oder Zieljahr vor dem Berichtsjahr"),
    ("Q01", "Pruefen", "[REVIEW]-Vermerk in comments oder 'Review' als Wert: offene Frage der Hiwis"),
]
RULE_SEV = {r[0]: r[1] for r in RULES}
RULE_TXT = {r[0]: r[2] for r in RULES}

log = []


def say(msg=""):
    print(msg)
    log.append(str(msg))


# ---- helpers ------------------------------------------------------------------------
def is_blank(v):
    return v is None or (isinstance(v, float) and np.isnan(v)) or (isinstance(v, str) and not v.strip())


def is_na_marker(v):
    return isinstance(v, str) and v.strip().lower() in NA_MARKERS


NOT_A_NUMBER = "<text>"


def to_num(v):
    """Number, or NaN for blank / n.a.; NOT_A_NUMBER if it is text that is not a number
    (a string sentinel: pandas turns a returned None into NaN)."""
    if is_blank(v) or is_na_marker(v):
        return np.nan
    if isinstance(v, (int, float, np.integer, np.floating)):
        return float(v)
    try:
        return float(str(v).strip().replace(",", "."))
    except ValueError:
        return NOT_A_NUMBER


def norm_text(s):
    return re.sub(r"\s+", " ", str(s).strip().lower())


def check(z, members):
    """All rules on the master rows z. Returns one row per finding."""
    out = []

    def add(rows, rule, column, hint=""):
        """hint: one text for all rows, or a Series with one text per row."""
        for i in rows:
            r = z.loc[i]
            h = hint.loc[i] if isinstance(hint, pd.Series) else hint
            out.append({"goal_id": r.get("goal_id"), "excel_row": i + 2, "year": r.get("year"),
                        "index": r.get("index"), "firm": r.get("firm"), "isin": r.get("isin"),
                        "goal": r.get("goal"), "column": column,
                        "value": None if column is None else r.get(column),
                        "rule": rule, "severity": RULE_SEV[rule],
                        "hint": RULE_TXT[rule] + (f" ({h})" if h else "")})

    goal = z["goal"]
    no_tgt = goal.astype(str).str.strip().str.lower() == C.NO_TARGETS.lower()
    placeholder = goal.map(is_blank)
    tgt = ~no_tgt & ~placeholder

    # -- structure --
    gid = pd.to_numeric(z["goal_id"], errors="coerce")
    add(z.index[gid.isna() | gid.duplicated(keep=False)], "S01", "goal_id")
    add(z.index[~z["year"].isin(YEARS)], "S02", "year")
    isin_ok = z["isin"].astype(str).str.fullmatch(r"[A-Z]{2}[A-Z0-9]{9}[0-9]")
    add(z.index[~isin_ok.fillna(False) | z["isin"].isna()], "S03", "isin")

    # -- sample and index (Eikon member lists, start of year) --
    mem = members.set_index(["year", "isin"])["index"]
    eikon_idx = [mem.get((y, i)) for y, i in zip(z["year"], z["isin"])]
    z = z.assign(_eikon=eikon_idx)
    has_isin = z["isin"].notna()
    add(z.index[has_isin & z["_eikon"].isna()], "I01", "isin")
    add(z.index[z["_eikon"].notna() & (z["index"] != z["_eikon"])], "I02", "index",
        "laut Eikon: " + z["_eikon"].astype(str))
    for i in z.index[z["_eikon"].notna() & z["index_coded"].notna() & (z["index_coded"] != z["_eikon"])]:
        add([i], "I03", "index_coded", f"laut Eikon: {z.at[i, '_eikon']}")
    present = set(zip(z["year"], z["isin"]))
    for _, m in members.iterrows():
        if (m["year"], m["isin"]) not in present:
            out.append({"goal_id": None, "excel_row": None, "year": m["year"], "index": m["index"],
                        "firm": m["name_common"], "isin": m["isin"], "goal": None, "column": None,
                        "value": None, "rule": "I04", "severity": RULE_SEV["I04"],
                        "hint": RULE_TXT["I04"]})
    add(z.index[placeholder], "I05", "goal")
    add(z.index[no_tgt], "I06", "goal")
    fy_tgt = set(zip(z.loc[tgt, "year"], z.loc[tgt, "isin"]))
    add(z.index[no_tgt & pd.Series([k in fy_tgt for k in zip(z["year"], z["isin"])], index=z.index)],
        "I07", "goal")

    # -- required fields (target rows) --
    for c in REQUIRED:
        add(z.index[tgt & z[c].map(is_blank)], "P01", c)

    # -- allowed values --
    for c, allowed in ALLOWED.items():
        v = z[c]
        filled = tgt & ~v.map(is_blank) & ~v.map(is_na_marker)
        if c == "benchmark_type":
            filled &= z["year"].isin(CODEBOOK_YEARS)
        dec = DECISION_VALUES.get(c, set())
        review = v.astype(str).str.strip().str.lower() == "review"
        add(z.index[filled & ~v.isin(allowed) & ~v.isin(dec) & ~review], "W01", c,
            "erlaubt: " + ", ".join(sorted(allowed)))
        add(z.index[filled & v.isin(dec)], "W02", c)
    gt = z["goal_type"]
    for i in z.index[tgt & gt.isin(GOAL_TYPE_TYPOS)]:
        add([i], "W01", "goal_type", f"richtig: {GOAL_TYPE_TYPOS[z.at[i, 'goal_type']]}")

    # -- numbers --
    num = {}
    for c in ["achievement_pct", "achievement_indicator", "weight_pct", "target_baseline_year",
              "target_horizon_year"]:
        parsed = z[c].map(to_num)
        text = parsed.map(lambda x: isinstance(x, str))
        review = z[c].astype(str).str.strip().str.lower() == "review"
        add(z.index[tgt & text & ~review], "W03", c)
        num[c] = pd.to_numeric(parsed.where(~text), errors="coerce")
    pct, ind, w = num["achievement_pct"], num["achievement_indicator"], num["weight_pct"]
    add(z.index[tgt & (pct < 0)], "W04", "achievement_pct")
    add(z.index[tgt & (pct > ACH_MAX_PLAUSIBLE)], "W05", "achievement_pct")
    add(z.index[tgt & ((w < 0) | (w > 1))], "W06", "weight_pct")
    for c in ["target_baseline_year", "target_horizon_year"]:
        y = num[c]
        add(z.index[tgt & y.notna() & ((y < YEAR_MIN) | (y > YEAR_MAX) | (y % 1 != 0))], "W07", c)
    add(z.index[tgt & ind.notna() & ~ind.isin([0, 1])], "W08", "achievement_indicator")

    # -- consistency --
    both = tgt & pct.notna() & ind.isin([0, 1])
    add(z.index[both & ((pct >= 1 - 1e-9).astype(int) != ind)], "K01", "achievement_indicator",
        "achievement_pct = " + pct.round(4).astype(str))
    only_one = tgt & (pct.notna() ^ ind.notna()) & (pct >= 0).fillna(True)
    add(z.index[only_one], "K02", "achievement_pct")
    esg, fin = z["is_ESG"] == "ESG", z["is_ESG"] == "Finanziell"
    dom = z["goal_domain"]
    esg_dom = dom.isin(["E", "S", "G"]) | dom.isin(DECISION_VALUES["goal_domain"])
    add(z.index[tgt & ((esg & dom.isin(["Accounting", "Market"])) | (fin & esg_dom))], "K03", "goal_domain")
    gtc = gt.replace(GOAL_TYPE_TYPOS)
    add(z.index[tgt & ((esg & (gtc == FIN_GOAL_TYPE)) | (fin & gtc.notna() & (gtc != FIN_GOAL_TYPE)))],
        "K04", "goal_type")
    wsum = (z.assign(_w=w)[tgt & w.notna()].groupby(["year", "isin", "is_STI_or_LTI"])["_w"]
            .agg(["sum", "size"]))
    for (y, i, plan), r in wsum[(wsum["sum"] - 1).abs() > WEIGHT_SUM_TOL].iterrows():
        rows = z.index[tgt & (z["year"] == y) & (z["isin"] == i) & (z["is_STI_or_LTI"] == plan)]
        add(rows[:1], "K05", "weight_pct", f"{plan}: Summe {r['sum']:.0%} ueber {int(r['size'])} Ziele")
    key = z["goal"].map(lambda s: norm_text(s) if isinstance(s, str) else s)
    dup = tgt & pd.DataFrame({"y": z["year"], "i": z["isin"], "g": key, "p": z["is_STI_or_LTI"]}
                             ).duplicated(keep=False)
    add(z.index[dup], "K06", "goal")
    quant, qual = z["is_quantitative"] == "Quantitativ", z["is_quantitative"] == "Qualitativ"
    no_ach = pct.isna() & ind.isna()
    bench = z["benchmark_type"]
    add(z.index[tgt & quant & no_ach], "K07", "is_quantitative", "keine Erreichung berichtet")
    add(z.index[tgt & quant & (bench == "none")], "K07", "benchmark_type", "benchmark_type = none")
    add(z.index[tgt & qual & bench.isin(["absolute", "relative"])], "K08", "benchmark_type")
    add(z.index[tgt & fin & qual], "K09", "is_quantitative")
    hb = z["has_baseline"].map(to_num).map(lambda x: np.nan if isinstance(x, str) else x)
    add(z.index[tgt & (pd.to_numeric(hb, errors="coerce") == 1) & num["target_baseline_year"].isna()],
        "K10", "target_baseline_year")
    yr = z["year"]
    add(z.index[tgt & (num["target_baseline_year"] > yr)], "K12", "target_baseline_year")
    add(z.index[tgt & (num["target_horizon_year"] < yr)], "K12", "target_horizon_year")
    cls_cols = ["is_ESG", "goal_domain", "goal_category", "is_quantitative"]
    k = z[tgt].assign(_g=key[tgt])
    for (i, g), grp in k.groupby(["isin", "_g"]):
        if grp["year"].nunique() < 2:
            continue
        for c in cls_cols:
            if grp[c].dropna().nunique() > 1:
                vals = "; ".join(f"{y}: {'/'.join(sorted(map(str, v.dropna().unique())))}"
                                 for y, v in grp.groupby("year")[c])
                add(grp.index, "K11", c, vals)

    # -- open questions of the coders --
    rev = z["comments"].astype(str).str.contains(r"\[review\]", case=False, na=False)
    rev_val = pd.Series(False, index=z.index)
    for c in z.columns:
        if c in ("review", "comments", "_eikon"):
            continue
        rev_val |= z[c].astype(str).str.strip().str.lower() == "review"
    add(z.index[rev | rev_val], "Q01", None)

    f = pd.DataFrame(out)
    return f.drop_duplicates(subset=["excel_row", "isin", "year", "rule", "column"]).reset_index(drop=True)


# ---- load ---------------------------------------------------------------------------
masters = sorted(C.MASTER_DIR.glob(C.MASTER_GLOB))
assert masters, f"no master file {C.MASTER_GLOB} in {C.MASTER_DIR}"
MASTER = masters[-1]
z = pd.read_excel(MASTER, sheet_name="Ziele")
members = pd.read_csv(C.DATA_RAW / "index_members" / "index_members_eikon.csv", encoding="utf-8-sig")
for c in z.columns:   # Excel cells with blanks around the text (e.g. "Outcome ") count as typed
    if z[c].dtype == object:
        z[c] = z[c].map(lambda s: s.strip() if isinstance(s, str) else s)
missing_cols = set(REQUIRED + list(ALLOWED) + ["goal_id", "year", "isin", "index", "index_coded",
                   "goal", "achievement_pct", "achievement_indicator", "weight_pct", "comments"]) - set(z.columns)
assert not missing_cols, f"columns missing in the master file: {missing_cols}"
assert members.groupby(["year", "index"]).size().to_dict() == {
    (y, i): n for y in YEARS for i, n in INDEX_SIZE.items()}, "member list is not 40/50/70 per year"
say(f"Read {MASTER.name}: {len(z)} rows; member list: {len(members)} rows")

# ---- self-test: plant one defect per rule, each rule must find it -------------------
t = z.copy()
tg = t.index[t["goal"].notna() & (t["goal"].astype(str).str.lower() != C.NO_TARGETS.lower())
             & (t["is_ESG"] == "ESG") & (t["year"] == 2025)]
r = list(tg[:20])
plants = {
    "S01": (r[0], "goal_id", t.at[r[1], "goal_id"]),
    "S02": (r[2], "year", 2019),
    "S03": (r[3], "isin", "DE12"),
    "W01": (r[4], "goal_category", "Outcom"),
    "W03": (r[5], "achievement_pct", "ca. 90%"),
    "W04": (r[6], "achievement_pct", -0.5),
    "W06": (r[7], "weight_pct", 20),
    "K01": (r[8], "achievement_pct", 0.5),
    "K03": (r[9], "goal_domain", "Accounting"),
    "P01": (r[10], "goal_category", None),
    "Q01": (r[11], "comments", "[REVIEW] unklar"),
    "W07": (r[12], "target_horizon_year", 3025),
    "I02": (r[13], "index", "XDAX"),
}
for rule, (i, col, val) in plants.items():
    t[col] = t[col].astype(object)
    t.at[i, col] = val
t.at[r[8], "achievement_indicator"] = 1          # K01: 50 % but "achieved"
t.at[r[14], "goal"] = t.at[r[15], "goal"]         # K06: duplicate row
for c in ["year", "isin", "is_STI_or_LTI"]:
    t.at[r[14], c] = t.at[r[15], c]
plants["K06"] = (r[14], "goal", None)
ft = check(t, members)
for rule, (i, col, val) in plants.items():
    hit = ft[(ft["excel_row"] == i + 2) & (ft["rule"] == rule)]
    assert len(hit), f"self-test: rule {rule} did not find the planted defect in row {i + 2}"
say(f"Self-test passed: {len(plants)} planted defects, each found by its rule.")

# ---- run on the real data -----------------------------------------------------------
f = check(z, members)
sev_order = {"Fehler": 0, "Entscheidung": 2, "Pruefen": 1}
f["_s"] = f["severity"].map(sev_order)
f = f.sort_values(["year", "index", "firm", "excel_row", "_s", "rule"], na_position="last").drop(columns="_s")

per_row = (f[f["excel_row"].notna()].groupby("excel_row")
           .apply(lambda g: pd.Series({
               "goal_id": g["goal_id"].iloc[0], "year": g["year"].iloc[0], "firm": g["firm"].iloc[0],
               "goal": g["goal"].iloc[0],
               "n_fehler": int((g["severity"] == "Fehler").sum()),
               "review_vorschlag": "; ".join(
                   f"{rr.rule} {rr.column + ': ' if isinstance(rr.column, str) else ''}{rr.hint}"
                   for rr in g.itertuples())}), include_groups=False)
           .reset_index())
summary = (f.pivot_table(index=["rule", "severity"], columns="year", values="hint", aggfunc="size",
                         fill_value=0).reset_index())
summary["beschreibung"] = summary["rule"].map(RULE_TXT)
summary["gesamt"] = summary[[c for c in summary.columns if isinstance(c, (int, np.integer))]].sum(axis=1)
rules_df = pd.DataFrame(RULES, columns=["rule", "severity", "beschreibung"])

# Label = everything after "Stand_" in the file name, so that a differently named working copy
# (e.g. "Stand_2026-12-15.xlsx.xlsx") cannot overwrite the check list of the regular Stand file.
assert re.search(r"Stand_\d{4}-\d{2}-\d{2}", MASTER.name), f"no Stand date in {MASTER.name}"
stand = MASTER.stem.split("Stand_", 1)[1].replace(".", "_")
OUT = C.MASTER_DIR / f"Pruefliste_{stand}_geprueft_{date.today().isoformat()}.xlsx"
with pd.ExcelWriter(OUT) as xw:
    f.to_excel(xw, sheet_name="Funde", index=False, freeze_panes=(1, 5))
    per_row.to_excel(xw, sheet_name="Je Zeile", index=False, freeze_panes=(1, 2))
    summary.to_excel(xw, sheet_name="Uebersicht", index=False)
    rules_df.to_excel(xw, sheet_name="Regeln", index=False)
assert OUT.stat().st_size > 0

# ---- run report ---------------------------------------------------------------------
n_rows_flagged = f["excel_row"].nunique()
say(f"\nFindings: {len(f)} ({(f['severity'] == 'Fehler').sum()} Fehler, "
    f"{(f['severity'] == 'Pruefen').sum()} Pruefen, {(f['severity'] == 'Entscheidung').sum()} Entscheidung) "
    f"in {n_rows_flagged} of {len(z)} master rows, plus {int(f['excel_row'].isna().sum())} missing firm-years")
say("\nPer rule and year:")
show = summary.drop(columns="beschreibung")
show.columns = [str(c) for c in show.columns]
say(show.to_string(index=False))
say(f"\nWrote {OUT}")
LOG = C.OUTPUT / "checks" / "2_4_validate_log.txt"
LOG.parent.mkdir(parents=True, exist_ok=True)
LOG.write_text("\n".join(log), encoding="utf-8")
say(f"Wrote {LOG}")
n_err = int((f["severity"] == "Fehler").sum())
if STRICT and n_err:
    say(f"--strict: {n_err} Fehler left, data not ready to freeze.")
    sys.exit(1)
