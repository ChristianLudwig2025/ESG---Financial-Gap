"""
2_1_load_targets.py
===================
Builds the target-level panel FY2023-FY2025 from the hand-coded Excel sheets and checks
it against the index member lists.

Reads:  config.FY2024_FILE (SSRN data, sheet "Ziele")
        config.BENNET_FILE  sheets "Ziele 2023", "Ziele 2025 SDAX"
        config.SIMON_FILE   sheet  "Ziele2025" (DAX)
        1_data/raw/index_members/index_members_eikon.csv  (from 2_0)
        0_setup/firm_crosswalk.csv  (hand-made: coded firm name -> ISIN, with reason)
Writes: 1_data/processed/targets_panel.parquet   one row per target (or per firm without targets)
        7_output/checks/korrekturliste.xlsx       everything the coders should check or fix
Check:  FY2024 = 1,033 targets, 698 with numeric achievement (SSRN Table 1);
        every coded firm is matched to an ISIN or listed; per index-year, members that do
        not appear in the data are listed.

Cleaning rules (all reported in the run report and the correction list, none silent):
- column names follow Codebook_EN.docx (company -> firm, achievement_binary -> achievement_indicator)
- rows with neither firm nor goal are empty rows and dropped
- rows with a firm but no goal and no is_ESG are firm records "no targets disclosed"
- spelling variants of category values are unified (VALUE_FIXES); coding questions
  (combined domains, new integration labels) are kept as coded and listed
- achievement "n.a"/"n.a." = not disclosed (missing); any other text = missing + listed
- the index used in the analysis is the Eikon member index at the start of the year;
  a differing coded index is listed
"""
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

MEMBERS_CSV = C.DATA_RAW / "index_members" / "index_members_eikon.csv"
CROSSWALK = C.CODES / "0_setup" / "firm_crosswalk.csv"
OUT_PANEL = C.DATA_PROCESSED / "targets_panel.parquet"
OUT_CHECKS = C.OUTPUT / "checks" / "korrekturliste.xlsx"
INDEX_CODE = {1: "DAX", 2: "MDAX", 3: "SDAX"}

# ---------------------------------------------------------------- 1. load
RENAME = {  # source column -> codebook name
    "company": "firm", "achievement_binary": "achievement_indicator",
    "target_unit in Tonnen CO2": "target_unit", "Comments": "comments", "Bermerkungen": "comments",
    "Quelle": "source", "weight_pct (Anteil % der ESG Ziele)": "weight_pct",
    "has_corridor (1 = threshold/target/cap disclosed, 0 = not disclosed in Kommentarspalte)": "has_corridor",
    "target_value ": "target_value", "target_baseline ": "target_baseline_year",
}
SOURCES = [  # (label, year, file, sheet, coder, indices covered)
    ("FY2023", 2023, C.BENNET_FILE, C.FY2023_SHEET, "Bennet", ["DAX", "MDAX", "SDAX"]),
    ("FY2024", 2024, C.FY2024_FILE, C.FY2024_SHEET, "SSRN", ["DAX", "MDAX", "SDAX"]),
    ("FY2025_SDAX", 2025, C.BENNET_FILE, C.FY2025_SDAX_SHEET, "Bennet", ["SDAX"]),
    ("FY2025_DAX", 2025, C.SIMON_FILE, C.FY2025_DAX_SHEET, "Simon", ["DAX"]),
]

report, issues = [], []


def say(msg):
    print(msg)
    report.append(msg)


def flag(df, mask, problem, value_col=None):
    """Add the rows in mask to the correction list; return how many."""
    for _, r in df.loc[mask].iterrows():
        issues.append({"sheet": r.get("sheet"), "coder": r.get("coder"), "excel_row": r.get("excel_row"),
                       "goal_id": r.get("goal_id"), "firm": r.get("firm"), "goal": r.get("goal"),
                       "problem": problem, "column": value_col,
                       "value": r.get(value_col) if value_col else None})
    return int(mask.sum())


# Two modes. "master": the master Excel built by 2_2 exists and is THE source (the coders
# correct and extend only that file). "sources": no master yet, read the four original sheets
# (used once, to build the master).
masters = sorted(C.MASTER_DIR.glob(C.MASTER_GLOB))
MODE = "master" if masters else "sources"
COVERED = {s[0]: s[5] for s in SOURCES} | {"FY2025_MDAX": ["MDAX"]}

frames = []
if MODE == "master":
    master = masters[-1]                      # latest "Stand" date
    raw = pd.read_excel(master, sheet_name="Ziele")
    raw = raw.rename(columns={"coded_by": "coder", "source_sheet": "sheet", "index": "index_member_file"})
    raw["excel_row"] = raw.index + 2          # row in the MASTER file
    for c in ["firm", "goal"]:
        raw[c] = raw[c].astype("string").str.strip().replace("", pd.NA)
    empty = raw["firm"].isna() & raw["goal"].isna()
    unknown = sorted(set(raw.loc[~empty, "sheet"].dropna()) - set(COVERED))
    assert not unknown, f"unknown source_sheet values in the master file: {unknown}"
    assert raw.loc[~empty, "sheet"].notna().all(), "rows without source_sheet in the master file"
    df = raw.loc[~empty].copy()
    df["year"] = pd.to_numeric(df["year"], errors="raise").astype(int)
    say(f"MODE master: read {len(raw)} rows from {master.name}, dropped {int(empty.sum())} empty rows "
        f"-> {len(df)} rows")
else:
    for label, year, path, sheet, coder, covered in SOURCES:
        raw = pd.read_excel(path, sheet_name=sheet)
        raw.columns = [str(c) for c in raw.columns]
        raw = raw.rename(columns=RENAME)
        raw["excel_row"] = raw.index + 2                 # Excel row number (header = row 1)
        n0 = len(raw)
        for c in ["firm", "goal"]:
            raw[c] = raw[c].astype("string").str.strip().replace("", pd.NA)
        empty = raw["firm"].isna() & raw["goal"].isna()
        d = raw.loc[~empty].copy()
        d["sheet"], d["year"], d["coder"] = label, year, coder
        if "year" in raw.columns:  # coded year differs from the sheet's year
            coded_year = pd.to_numeric(raw.loc[~empty, "year"], errors="coerce")
            d["year_coded"] = coded_year
        say(f"MODE sources. {label}: read {n0} rows from {Path(path).name} [{sheet}], dropped "
            f"{int(empty.sum())} empty rows (no firm, no goal) -> {len(d)} rows")
        frames.append(d)
    df = pd.concat(frames, ignore_index=True)

# ---------------------------------------------------------------- 2. clean values
VALUE_FIXES = {
    "is_quantitative": {"Qunatitativ": "Quantitativ"},
    "integration": {"additiv": "Additiv"},
}
for col in ["is_ESG", "goal_domain", "goal_type", "goal_category", "is_quantitative",
            "is_STI_or_LTI", "integration"]:
    df[col] = df[col].astype("string").str.strip().replace("", pd.NA)
    for bad, good in VALUE_FIXES.get(col, {}).items():
        n = int((df[col] == bad).sum())
        if n:
            df.loc[df[col] == bad, col] = good
            say(f"  unified {col}: '{bad}' -> '{good}' ({n} rows)")

if MODE == "master":
    # convention of the master file: goal = NO_TARGETS for a firm-year without disclosed
    # targets; an empty goal is a placeholder still to be coded
    df["no_targets_disclosed"] = df["goal"].str.lower() == C.NO_TARGETS.lower()
    df["to_be_coded"] = df["goal"].isna() & df["is_ESG"].isna()
    df.loc[df["no_targets_disclosed"], "goal"] = pd.NA
else:
    df["no_targets_disclosed"] = df["goal"].isna() & df["is_ESG"].isna()
    df["to_be_coded"] = False
say(f"  firm rows without targets: {int(df.no_targets_disclosed.sum())}, "
    f"placeholders still to be coded: {int(df.to_be_coded.sum())}")
targets = ~df["no_targets_disclosed"] & ~df["to_be_coded"]
NA_WORDS = {"n.a", "n.a.", "na", "n/a"}


def parse_share(s):
    """Achievement as a share (1.0 = 100%). 'n.a' -> missing (not disclosed)."""
    if pd.isna(s):
        return np.nan, "missing"
    if isinstance(s, (int, float, np.number)):
        return float(s), "numeric"
    t = str(s).strip()
    if t.lower() in NA_WORDS:
        return np.nan, "n.a."
    return np.nan, "text"


parsed = df["achievement_pct"].map(parse_share)
df["achievement_share"] = [p[0] for p in parsed]
df["achievement_pct_status"] = [p[1] for p in parsed]
ind = df["achievement_indicator"]
df["achievement_ind"] = pd.to_numeric(ind.where(ind.isin([0, 1, "0", "1"])), errors="coerce")

# ---------------------------------------------------------------- 3. correction list (values)
say("\nValue checks (target rows only):")
say(f"  achievement_pct is text: "
    f"{flag(df, targets & (df.achievement_pct_status == 'text'), 'achievement_pct is text, not a number', 'achievement_pct')}")
say(f"  achievement_pct < 0: {flag(df, targets & (df.achievement_share < 0), 'negative achievement', 'achievement_pct')}")
say(f"  achievement_pct > 3 (300%): "
    f"{flag(df, targets & (df.achievement_share > 3), 'achievement above 300%', 'achievement_pct')}")
bad_ind = targets & ind.notna() & df["achievement_ind"].isna() & \
    ~ind.astype(str).str.strip().str.lower().isin(NA_WORDS)
say(f"  achievement_indicator not 0/1/n.a.: "
    f"{flag(df, bad_ind, 'achievement_indicator not 0, 1 or n.a.', 'achievement_indicator')}")
incons = targets & df.achievement_share.notna() & df.achievement_ind.notna() & (
    (df.achievement_share >= 1) != (df.achievement_ind == 1))
say(f"  indicator inconsistent with pct (>=100% <-> 1): "
    f"{flag(df, incons, 'achievement_indicator does not match achievement_pct (>=100% means 1)', 'achievement_pct')}")
only_ind = targets & df.achievement_share.isna() & df.achievement_ind.notna()
say(f"  indicator given, pct missing (allowed by codebook 5.4): {int(only_ind.sum())} (not listed)")
for col, allowed in {"is_ESG": {"ESG", "Finanziell"},
                     "goal_domain": {"E", "S", "G", "Accounting", "Market"},
                     "goal_category": {"Input", "Output", "Outcome"},
                     "is_quantitative": {"Quantitativ", "Qualitativ"},
                     "is_STI_or_LTI": {"STI", "LTI"}}.items():
    m = targets & ~df[col].isin(allowed)
    say(f"  {col} missing or not in {sorted(allowed)}: "
        f"{flag(df, m, f'{col} missing or not one of {sorted(allowed)}', col)}")
say(f"  integration values: {df.loc[targets, 'integration'].value_counts(dropna=False).to_dict()}")

# ---------------------------------------------------------------- 4. match firms to members
members = pd.read_csv(MEMBERS_CSV, encoding="utf-8-sig")
LEGAL = r"\b(ag|se|kgaa|gmbh|co|plc|nv|n v|sa|s a|holding|holdings|group|vz|ord|inc|ltd|& co|und)\b"


UMLAUT = str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "Ae", "Ö": "Oe", "Ü": "Ue", "ß": "ss"})


def norm(name):
    # German umlauts as Eikon writes them (Boerse, Rueck), then strip accents and legal forms
    t = str(name).translate(UMLAUT)
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9 &]", " ", t)
    t = re.sub(LEGAL, " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


key_to_isin = {}
for _, r in members.drop_duplicates("isin").iterrows():
    for nm in (r["name_common"], r["name_eikon"]):
        if pd.notna(nm):
            key_to_isin.setdefault(norm(nm), set()).add(r["isin"])
cw = pd.read_csv(CROSSWALK, dtype=str, keep_default_na=False, encoding="utf-8")
cw_map = dict(zip(cw["name_coded"].str.strip(), cw["isin"].str.strip()))  # "" = known non-member

firm_names = df["firm"].dropna().unique()
match = {}
for nm in firm_names:
    if nm in cw_map:
        match[nm] = (cw_map[nm] or None, "crosswalk" if cw_map[nm] else "non-member")
        continue
    hits = key_to_isin.get(norm(nm), set())
    match[nm] = (next(iter(hits)), "name") if len(hits) == 1 else (None, f"unmatched ({len(hits)} hits)")
name_isin = df["firm"].map(lambda n: match[n][0] if n in match else None)
if "isin" in df.columns:   # master mode: the ISIN in the file wins, the name fills gaps
    df["isin"] = df["isin"].astype("string").str.strip().replace("", pd.NA).fillna(name_isin)
else:
    df["isin"] = name_isin
how = pd.Series({n: v[1] for n, v in match.items()})
say(f"\nFirm matching: {len(firm_names)} coded names: {how.str.split(' ').str[0].value_counts().to_dict()}")
no_isin_names = set(df.loc[df["isin"].isna(), "firm"].dropna())
unmatched = sorted(n for n in how.index[how.str.startswith("unmatched")] if n in no_isin_names)
for n in unmatched:
    say(f"  UNMATCHED (add to firm_crosswalk.csv): {n!r}")
assert not unmatched, f"{len(unmatched)} coded firm names neither matched nor in the crosswalk"

# ---------------------------------------------------------------- 5. membership checks
mem = members.rename(columns={"index": "index_member"})[["year", "isin", "index_member", "name_common"]]
n_before = len(df)
df = df.merge(mem, on=["year", "isin"], how="left", validate="m:1")
assert len(df) == n_before, "member merge changed the row count"
if MODE == "sources":
    df["index_coded"] = pd.to_numeric(df["index"], errors="coerce").map(INDEX_CODE)
else:
    df["index_coded"] = df["index_coded"].astype("string").str.strip().replace("", pd.NA)
say("\nMembership checks (sample = members at the start of the year):")
firm_rows = df[~df["to_be_coded"]].groupby(["sheet", "year", "firm"], dropna=False).agg(
    isin=("isin", "first"), index_member=("index_member", "first"),
    index_coded=("index_coded", lambda s: s.dropna().mode().iat[0] if s.notna().any() else None),
    n_rows=("goal", "size"), excel_row=("excel_row", "min"), coder=("coder", "first")).reset_index()
covered = COVERED
SHEET_YEAR = {"FY2023": 2023, "FY2024": 2024, "FY2025_SDAX": 2025, "FY2025_DAX": 2025, "FY2025_MDAX": 2025}


def flag_firm(mask, problem):
    for _, r in firm_rows.loc[mask].iterrows():
        issues.append({"sheet": r["sheet"], "coder": r["coder"], "excel_row": r["excel_row"],
                       "firm": r["firm"], "problem": problem, "column": "index",
                       "value": f"coded {r['index_coded']}, member {r['index_member']}"})
    return int(mask.sum())


say(f"  coded firm is no member at the start of the year: "
    f"{flag_firm(firm_rows.index_member.isna(), 'firm not in DAX/MDAX/SDAX at the start of the year (Eikon)')}")
m = firm_rows.index_member.notna() & firm_rows.index_coded.notna() & (firm_rows.index_member != firm_rows.index_coded)
say(f"  coded index differs from member index: {flag_firm(m, 'coded index differs from index at start of year')}")
m = firm_rows.index_member.notna() & firm_rows.index_coded.isna()
say(f"  index not coded: {flag_firm(m, 'index not coded')}")
m = firm_rows.apply(lambda r: pd.notna(r.index_member) and r.index_member not in covered[r.sheet], axis=1)
say(f"  member of an index this sheet does not cover: "
    f"{flag_firm(m, 'firm belongs to an index this sheet does not cover')}")
dups = firm_rows.dropna(subset=["isin"]).groupby(["year", "isin"])["sheet"].nunique()
say(f"  same firm in two sheets of one year: {int((dups > 1).sum())}")

missing = []
for label in (list(covered) if MODE == "master" else [s[0] for s in SOURCES]):
    year = SHEET_YEAR[label]
    for idx in covered[label]:
        mem_y = members[(members.year == year) & (members["index"] == idx)]
        present = set(df.loc[df.year == year, "isin"].dropna())
        for _, r in mem_y[~mem_y["isin"].isin(present)].iterrows():
            missing.append({"sheet": label, "year": year, "index": idx, "isin": r["isin"],
                            "firm_eikon": r.name_common})
missing = pd.DataFrame(missing)
say(f"  members with no row at all (neither targets nor 'no targets'): {len(missing)}")
if len(missing):
    say(missing.groupby(["sheet", "index"]).size().to_string())
tbc = df[df["to_be_coded"]].groupby(["sheet", "index_member"], dropna=False).size()
say(f"  placeholders still to be coded: {int(df['to_be_coded'].sum())}")
if len(tbc):
    say(tbc.to_string())
if MODE == "sources":
    say("  MDAX FY2025 is not in the source sheets: its 50 members are not checked here.")

# ---------------------------------------------------------------- 6. assemble and check
df["index_analysis"] = df["index_member"]      # the index the analysis uses
fy24 = df[(df.sheet == "FY2024") & targets]
n24, n24_ach = len(fy24), int(fy24.achievement_share.notna().sum())
say(f"\nFY2024 check: {n24} targets (SSRN {C.FY2024_N_TARGETS}), {n24_ach} with numeric "
    f"achievement (SSRN {C.FY2024_N_WITH_ACHIEV})")
if MODE == "sources":
    assert n24 == C.FY2024_N_TARGETS and n24_ach == C.FY2024_N_WITH_ACHIEV, "FY2024 differs from the SSRN data"
elif (n24, n24_ach) != (C.FY2024_N_TARGETS, C.FY2024_N_WITH_ACHIEV):
    say("  NOTE: FY2024 in the master file differs from the SSRN data (corrections or new sample).")

keep = ["sheet", "coder", "excel_row", "year", "year_coded", "goal_id", "firm", "isin", "name_common",
        "index_coded", "index_member", "index_analysis", "no_targets_disclosed", "to_be_coded", "goal", "is_ESG",
        "goal_domain", "goal_type", "goal_category", "is_quantitative", "is_STI_or_LTI", "integration",
        "achievement_pct", "achievement_pct_status", "achievement_share", "achievement_indicator",
        "achievement_ind", "weight_pct", "benchmark_type", "has_baseline", "has_corridor", "target_value",
        "target_unit", "target_baseline_year", "target_horizon_year", "co2_target_preexisting",
        "comments", "source", "Anteil am Finanziell / ESG", "Gesamt-Gewichtung", "ESG_weight",
        "revenue_2023", "revenue_2024", "leverage_2023", "leverage_2024", "branche", "review",
        "goal_id_source"]
panel = df[[c for c in keep if c in df.columns]].copy()
for c in ["achievement_pct", "achievement_indicator", "goal_id", "weight_pct", "target_value",
          "target_baseline_year", "target_horizon_year", "co2_target_preexisting", "has_baseline",
          "has_corridor", "Anteil am Finanziell / ESG", "Gesamt-Gewichtung", "comments", "source",
          "benchmark_type", "target_unit"]:
    if c in panel.columns:   # raw columns with mixed types are stored as text
        panel[c] = panel[c].astype("string")

# ---------------------------------------------------------------- 7. write and report
OUT_PANEL.parent.mkdir(parents=True, exist_ok=True)
OUT_CHECKS.parent.mkdir(parents=True, exist_ok=True)
panel.to_parquet(OUT_PANEL, index=False)
issues_df = pd.DataFrame(issues).sort_values(["sheet", "excel_row"], na_position="last")
with pd.ExcelWriter(OUT_CHECKS) as xw:
    issues_df.to_excel(xw, sheet_name="Korrekturen", index=False)
    missing.to_excel(xw, sheet_name="Fehlende Mitglieder", index=False)
assert OUT_PANEL.stat().st_size > 0 and OUT_CHECKS.stat().st_size > 0

say("\nPanel by sheet:")
say(panel.groupby("sheet").agg(rows=("firm", "size"), firms=("isin", "nunique"),
                               targets=("goal", "count"),
                               to_be_coded=("to_be_coded", "sum"),
                               no_target_firms=("no_targets_disclosed", "sum"),
                               with_achievement=("achievement_share", "count")).to_string())
say(f"\nWrote {OUT_PANEL} ({len(panel)} rows)")
say(f"Wrote {OUT_CHECKS}: {len(issues_df)} corrections, {len(missing)} missing members")
(C.OUTPUT / "checks" / "2_1_load_targets_log.txt").write_text("\n".join(report), encoding="utf-8")
