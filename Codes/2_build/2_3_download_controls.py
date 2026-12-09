"""
2_3_download_controls.py
========================
Downloads the firm controls for every firm in the target panel from Eikon, by ISIN:
revenue, total debt, total assets (EUR, fiscal years 2021-2025), the TRBC economic sector,
and the Refinitiv ESG scores and CO2 emissions (scope 1 and 2) per fiscal year.

The paper's controls are lagged by one year (Section 3): targets of year t get revenue and
leverage of fiscal year t-1. Leverage = total debt / total assets x 100 (percent), industry =
TRBC economic sector. Both definitions are checked against the SSRN FY2024 file below.

Run by hand, at a machine where Eikon / Workspace is running (not part of run_all.py):
    .venv/Scripts/python.exe Codes/2_build/2_3_download_controls.py

Reads:  Codes/1_data/processed/targets_panel.parquet  (ISINs of all coded firms, from 2_1)
        Codes/1_data/raw/index_members/index_members_eikon.csv  (ISINs and RICs, from 2_0)
        Codes/1_data/raw/fy2024/Analysis_goal_achievement.xlsx  (SSRN controls, known answer)
        Eikon API; EIKON_API_KEY from the repo's .env (never committed)
Writes: Codes/1_data/raw/controls/controls_eikon_fy.csv       one row per ISIN x fiscal year
        Codes/1_data/raw/controls/controls_eikon_static.csv   one row per ISIN (sector, name)
        Codes/1_data/raw/controls/controls_firm_year.csv      one row per ISIN x target year,
                                                              lagged controls ready to merge
        Codes/1_data/raw/controls/controls_eikon_log.txt
        (all licensed Refinitiv data: untracked)
Checks: unique ISIN x fiscal year; positive revenue; leverage within 0-100; every panel
        firm-year has lagged controls (missing ones listed); the SSRN FY2024 controls are
        reproduced (revenue_2023, leverage_2023, branche).
"""
import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

FISCAL_YEARS = [2021, 2022, 2023, 2024, 2025]   # targets 2023-2025 need FY2022-2024; the
                                                # others serve changes (ESG, ratcheting)
TARGET_YEARS = [2023, 2024, 2025]
BATCH = 10               # instruments per request (the server times out now and then)
RETRIES = 4
PAUSE_S = 10             # wait before a retry after a server error

# Known-answer tolerances, fixed before the first comparison with the SSRN file.
# Eikon restates figures now and then, so a small share of mismatches is expected.
REV_TOL_REL = 0.01       # revenue within 1 %
LEV_TOL_ABS = 0.5        # leverage within 0.5 percentage points
MIN_MATCH_SHARE = 0.80   # below this share the definition (not a restatement) is wrong

PANEL_FILE = C.DATA_PROCESSED / "targets_panel.parquet"
MEMBERS_FILE = C.DATA_RAW / "index_members" / "index_members_eikon.csv"
OUT_DIR = C.DATA_RAW / "controls"
OUT_FY = OUT_DIR / "controls_eikon_fy.csv"
OUT_STATIC = OUT_DIR / "controls_eikon_static.csv"
OUT_FIRM_YEAR = OUT_DIR / "controls_firm_year.csv"
OUT_LOG = OUT_DIR / "controls_eikon_log.txt"

log = []


def say(msg=""):
    print(msg)
    log.append(str(msg))


# ---- Eikon setup ------------------------------------------------------------
load_dotenv(C.REPO / ".env")
key = os.getenv("EIKON_API_KEY") or os.getenv("EIKON_KEY")
if not key:
    sys.exit(f"No EIKON_API_KEY found. Put the line EIKON_API_KEY=... into {C.REPO / '.env'}")
import eikon as ek  # noqa: E402

ek.set_app_key(key)


def get_data(instruments, fields, params=None):
    """ek.get_data with retries; the ESG endpoint answers 500 (timeout) now and then."""
    for attempt in range(1, RETRIES + 1):
        try:
            df, err = ek.get_data(instruments, fields, params or {})
            if df is None:
                raise RuntimeError(f"no data frame returned: {err}")
            return df
        except Exception as e:  # EikonError, network errors: retry, then give up loudly
            say(f"   request failed (attempt {attempt}/{RETRIES}): {str(e)[:150]}")
            if attempt == RETRIES:
                raise
            time.sleep(PAUSE_S * attempt)


def in_batches(instruments, fields, params=None):
    parts = []
    for i in range(0, len(instruments), BATCH):
        parts.append(get_data(instruments[i:i + BATCH], fields, params))
    return pd.concat(parts, ignore_index=True)


# ---- Universe: every ISIN in the target panel and in the member lists --------
panel = pd.read_parquet(PANEL_FILE)
members = pd.read_csv(MEMBERS_FILE, encoding="utf-8-sig")
panel_isins = set(panel["isin"].dropna())
member_isins = set(members["isin"].dropna())
isins = sorted(panel_isins | member_isins)
assert all(len(i) == 12 for i in isins), "an ISIN does not have 12 characters"
ric_of = members.drop_duplicates("isin").set_index("isin")["ric"].to_dict()
say(f"Read {PANEL_FILE.name}: {len(panel)} rows, {len(panel_isins)} ISINs")
say(f"Read {MEMBERS_FILE.name}: {len(members)} rows, {len(member_isins)} ISINs")
say(f"Universe: {len(isins)} ISINs")

# ---- Download ---------------------------------------------------------------
PERIODS = {"SDate": 0, "EDate": -6, "Period": "FY0", "Frq": "FY"}   # latest 7 fiscal years

# Each financial item is requested on its own, with its own fiscal period, and merged on
# ISIN x fiscal year afterwards: in one mixed request Eikon aligns all columns on the first
# field's periods, which is empty for banks and insurers (TR.Revenue has no value there).
# Revenue = "Revenue from Business Activities - Total" (TR.F.TotRevBizActiv): it exists for
# financial firms too and is the field the SSRN file used (Deutsche Bank, Commerzbank,
# Allianz, Hannover Rueck match exactly; checked 09.12.2026).
FIN_ITEMS = {"revenue_eur": "TR.F.TotRevBizActiv",
             "total_debt_eur": "TR.TotalDebt",
             "total_assets_eur": "TR.TotalAssetsReported"}
ESG_FIELDS = ["TR.TRESGScore.fperiod", "TR.TRESGScore", "TR.EnvironmentPillarScore",
              "TR.SocialPillarScore", "TR.GovernancePillarScore",
              "TR.CO2DirectScope1", "TR.CO2IndirectScope2"]
STATIC_FIELDS = ["TR.CommonName", "TR.TRBCEconomicSector"]


def fiscal_year(fperiod):
    s = fperiod.astype(str).str.extract(r"FY(\d{4})")[0]
    return pd.to_numeric(s, errors="coerce")


def download_item(instruments, name, field):
    """One financial item per ISIN x fiscal year, in EUR, with its own period labels."""
    df = in_batches(instruments, [f"{field}.fperiod", f"{field}.periodenddate", field],
                    {**PERIODS, "Curn": "EUR", "Scale": 0})
    value_col = [c for c in df.columns if c not in
                 ("Instrument", "Financial Period Absolute", "Period End Date")]
    assert len(value_col) == 1, f"{field}: unexpected columns {list(df.columns)}"
    df = df.rename(columns={"Instrument": "isin", "Period End Date": f"period_end_{name}",
                            value_col[0]: name})
    df["fiscal_year"] = fiscal_year(df["Financial Period Absolute"])
    df[name] = pd.to_numeric(df[name], errors="coerce")
    return df.dropna(subset=["fiscal_year", name])[["isin", "fiscal_year", f"period_end_{name}", name]]


def download(instruments):
    items = [download_item(instruments, n, f) for n, f in FIN_ITEMS.items()]
    esg = in_batches(instruments, ESG_FIELDS, PERIODS)
    static = in_batches(instruments, STATIC_FIELDS)
    return items, esg, static


say("\nDownloading by ISIN ...")
items, esg, static = download(isins)


def has_fin(items):
    return set(items[0]["isin"])     # ISINs with any revenue


# Fallback: ISINs without any revenue are retried with the RIC from the member list
# (RICs of delisted firms often still carry their history).
missing = [i for i in isins if i not in has_fin(items) and i in ric_of]
no_fin = [i for i in isins if i not in has_fin(items)]
if missing:
    say(f"{len(missing)} ISINs without revenue; retrying with their RIC")
    rics = [ric_of[i] for i in missing]
    i2, e2, s2 = download(rics)
    isin_of_ric = {ric_of[i]: i for i in missing}
    for d in i2:
        d["isin"] = d["isin"].map(isin_of_ric)
    for d in (e2, s2):
        d["Instrument"] = d["Instrument"].map(isin_of_ric)
    recovered = has_fin(i2)
    say(f"   recovered by RIC: {len(recovered)}")
    items = [pd.concat([a[~a["isin"].isin(recovered)], b[b["isin"].isin(recovered)]])
             for a, b in zip(items, i2)]
    esg = pd.concat([esg[~esg["Instrument"].isin(recovered)], e2[e2["Instrument"].isin(recovered)]])
    static = pd.concat([static[~static["Instrument"].isin(recovered)],
                        s2[s2["Instrument"].isin(recovered)]])
    no_fin = [i for i in no_fin if i not in recovered]
say(f"ISINs without any revenue in Eikon: {len(no_fin)} {no_fin}")

# ---- Tidy: one row per ISIN x fiscal year ------------------------------------
fin = None
for d in items:
    d["fiscal_year"] = d["fiscal_year"].astype(int)
    d.drop_duplicates(inplace=True)
    dup = d.duplicated(["isin", "fiscal_year"], keep=False)
    assert not dup.any(), f"conflicting rows per ISIN x fiscal year:\n{d[dup]}"
    fin = d if fin is None else fin.merge(d, on=["isin", "fiscal_year"], how="outer",
                                          validate="1:1")
fin["period_end"] = fin["period_end_revenue_eur"]

esg = esg.rename(columns={"Instrument": "isin", "Financial Period Absolute": "fperiod",
                          "ESG Score": "esg_score", "Environmental Pillar Score": "env_score",
                          "Social Pillar Score": "soc_score",
                          "Governance Pillar Score": "gov_score",
                          "CO2 Equivalent Emissions Direct, Scope 1": "co2_scope1_t",
                          "CO2 Equivalent Emissions Indirect, Scope 2": "co2_scope2_t"})
esg["fiscal_year"] = fiscal_year(esg["fperiod"])
esg = esg.dropna(subset=["fiscal_year"])
esg_cols = [c for c in ["esg_score", "env_score", "soc_score", "gov_score",
                        "co2_scope1_t", "co2_scope2_t"] if c in esg.columns]
unnamed = set(esg.columns) - set(esg_cols) - {"isin", "fperiod", "fiscal_year"}
assert not unnamed, f"unexpected ESG column names from Eikon (rename them): {unnamed}"
for c in esg_cols:
    esg[c] = pd.to_numeric(esg[c], errors="coerce")

for d in (fin, esg):
    d["fiscal_year"] = d["fiscal_year"].astype(int)
    d.drop(d[~d["fiscal_year"].isin(FISCAL_YEARS)].index, inplace=True)
    # Eikon repeats a row now and then; identical duplicates are dropped, others stop the run
    d.drop_duplicates(inplace=True)
    dup = d.duplicated(["isin", "fiscal_year"], keep=False)
    assert not dup.any(), f"conflicting rows per ISIN x fiscal year:\n{d[dup]}"

fy = fin[["isin", "fiscal_year", "period_end", "revenue_eur", "total_debt_eur",
          "total_assets_eur"]].merge(esg[["isin", "fiscal_year"] + esg_cols],
                                     on=["isin", "fiscal_year"], how="outer", validate="1:1")
fy["leverage_pct"] = 100 * fy["total_debt_eur"] / fy["total_assets_eur"]
fy = fy.sort_values(["isin", "fiscal_year"]).reset_index(drop=True)

static = static.rename(columns={"Instrument": "isin", "Company Common Name": "name_eikon",
                                "TRBC Economic Sector Name": "trbc_sector"})
static = static[["isin", "name_eikon", "trbc_sector"]].drop_duplicates()
static["trbc_sector"] = static["trbc_sector"].replace("", np.nan)
assert static["isin"].is_unique, "static download has duplicated ISINs"

# ---- Lagged controls per target year (target year t <- fiscal year t-1) ------
lag = fy[["isin", "fiscal_year", "revenue_eur", "leverage_pct"] + esg_cols].copy()
lag["year"] = lag["fiscal_year"] + 1
lag = lag.rename(columns={"fiscal_year": "fiscal_year_lag", "revenue_eur": "revenue_lag",
                          "leverage_pct": "leverage_lag",
                          **{c: f"{c}_lag" for c in esg_cols}})
lag["log_revenue_lag"] = np.log(lag["revenue_lag"].where(lag["revenue_lag"] > 0))
firm_years = panel.dropna(subset=["isin"])[["isin", "year"]].drop_duplicates()
firm_year = (firm_years.merge(lag, on=["isin", "year"], how="left", validate="1:1")
             .merge(static[["isin", "trbc_sector"]], on="isin", how="left", validate="m:1")
             .rename(columns={"trbc_sector": "branche"}))
assert len(firm_year) == len(firm_years), "lag merge changed the number of firm-years"

# ---- Checks -----------------------------------------------------------------
problems, notes = [], []
bad_rev = fy[fy["revenue_eur"] <= 0]
if len(bad_rev):
    notes.append(f"{len(bad_rev)} ISIN x FY with revenue <= 0: "
                 f"{bad_rev[['isin', 'fiscal_year']].values.tolist()}")
bad_lev = fy[(fy["leverage_pct"] < 0) | (fy["leverage_pct"] > 100)]
if len(bad_lev):
    notes.append(f"{len(bad_lev)} ISIN x FY with leverage outside 0-100: "
                 f"{bad_lev[['isin', 'fiscal_year', 'leverage_pct']].round(1).values.tolist()}")
no_ctrl = firm_year[firm_year[["log_revenue_lag", "leverage_lag", "branche"]].isna().any(axis=1)]
names = panel.drop_duplicates("isin").set_index("isin")["firm"]
if len(no_ctrl):
    notes.append(f"{len(no_ctrl)} panel firm-years lack a lagged control (IPO, spin-off or "
                 "no Eikon data); list:\n      " + "\n      ".join(
                     f"{r.year} {names.get(r.isin, '')} ({r.isin}): "
                     f"rev {'ok' if pd.notna(r.log_revenue_lag) else 'MISSING'}, "
                     f"lev {'ok' if pd.notna(r.leverage_lag) else 'MISSING'}, "
                     f"sector {'ok' if pd.notna(r.branche) else 'MISSING'}"
                     for r in no_ctrl.sort_values(["year", "isin"]).itertuples()))

# Known answer: the SSRN FY2024 controls (revenue_2023, leverage_2023, branche) by firm.
ssrn = pd.read_excel(C.FY2024_FILE, sheet_name=C.FY2024_SHEET)
ssrn["company"] = ssrn["company"].astype(str).str.strip()
ssrn_firm = ssrn.groupby("company")[["branche", "revenue_2023", "leverage_2023"]].first()
for c in ["revenue_2023", "leverage_2023"]:
    ssrn_firm[c] = pd.to_numeric(ssrn_firm[c], errors="coerce")
isin_2024 = (panel[panel["year"] == 2024].dropna(subset=["isin"])
             .assign(firm=lambda d: d["firm"].astype(str).str.strip())
             .drop_duplicates("firm").set_index("firm")["isin"])
ka = ssrn_firm.join(isin_2024.rename("isin"), how="left")
n_no_isin = ka["isin"].isna().sum()
ka = ka.dropna(subset=["isin"]).reset_index().merge(
    fy[fy["fiscal_year"] == 2023][["isin", "revenue_eur", "leverage_pct"]], on="isin",
    how="left").merge(static[["isin", "trbc_sector"]], on="isin", how="left")
ka["rev_ok"] = (ka["revenue_eur"] / ka["revenue_2023"] - 1).abs() <= REV_TOL_REL
ka["lev_ok"] = (ka["leverage_pct"] - ka["leverage_2023"]).abs() <= LEV_TOL_ABS
ka["sec_ok"] = ka["trbc_sector"].astype(str).str.strip() == ka["branche"].astype(str).str.strip()
say(f"\nKnown answer: SSRN FY2024 controls of {len(ka)} firms "
    f"({n_no_isin} SSRN firms without ISIN in the panel skipped)")
for col, label in [("rev_ok", f"revenue FY2023 within {REV_TOL_REL:.0%}"),
                   ("lev_ok", f"leverage FY2023 within {LEV_TOL_ABS} pp"),
                   ("sec_ok", "TRBC sector = branche")]:
    share = ka[col].mean()
    say(f"   {label}: {ka[col].sum()} of {len(ka)} ({share:.0%})")
    if share < MIN_MATCH_SHARE:
        problems.append(f"known answer failed: {label} only {share:.0%} "
                        f"(< {MIN_MATCH_SHARE:.0%}); the definition differs from the SSRN file")
mism = ka[~(ka["rev_ok"] & ka["lev_ok"] & ka["sec_ok"])].copy()
# Explain the mismatches: (a) the SSRN value is the firm's FY2024 value (fiscal year ending
# in 2024, i.e. not lagged; typical for fiscal years ending in September), (b) the SSRN value
# belongs to another firm (row swap in the SSRN file), (c) anything else.
rev24 = fy[fy["fiscal_year"] == 2024].set_index("isin")["revenue_eur"]
rev23 = fy[fy["fiscal_year"] == 2023].set_index("isin")["revenue_eur"]


def explain(r):
    isin, rev = r["isin"], r["revenue_2023"]     # r.isin would be the Series method
    if pd.isna(rev):
        return "no SSRN revenue"
    if r["rev_ok"]:
        return "revenue ok, leverage or sector differs"
    if isin in rev24 and abs(rev24[isin] / rev - 1) <= 0.001:
        return "SSRN = FY2024 (not lagged)"
    other = rev23[(rev23 / rev - 1).abs() <= 0.001].drop(isin, errors="ignore")
    if len(other):
        return "SSRN = values of " + ", ".join(names.get(i, i) for i in other.index)
    return "other (restatement or definition)"


mism["explanation"] = mism.apply(explain, axis=1)
say("   Mismatches by explanation:")
say("      " + mism["explanation"].str.replace(r"SSRN = values of .*", "SSRN = another firm's values",
                                                regex=True).value_counts().to_string()
    .replace("\n", "\n      "))
if len(mism):
    say("   Firms that differ from the SSRN file:")
    show = mism[["company", "revenue_2023", "revenue_eur", "leverage_2023", "leverage_pct",
                 "branche", "trbc_sector", "explanation"]].copy()
    show[["revenue_2023", "revenue_eur"]] = (show[["revenue_2023", "revenue_eur"]] / 1e6).round(1)
    show[["leverage_2023", "leverage_pct"]] = show[["leverage_2023", "leverage_pct"]].round(2)
    say(show.rename(columns={"revenue_2023": "rev_ssrn_m", "revenue_eur": "rev_eikon_m",
                             "leverage_2023": "lev_ssrn", "leverage_pct": "lev_eikon",
                             "branche": "sector_ssrn", "trbc_sector": "sector_eikon"})
        .to_string(index=False))

# ---- Write ------------------------------------------------------------------
OUT_DIR.mkdir(parents=True, exist_ok=True)
fy.to_csv(OUT_FY, index=False, encoding="utf-8-sig")
static.to_csv(OUT_STATIC, index=False, encoding="utf-8-sig")
firm_year.sort_values(["year", "isin"]).to_csv(OUT_FIRM_YEAR, index=False, encoding="utf-8-sig")
for p in (OUT_FY, OUT_STATIC, OUT_FIRM_YEAR):
    assert p.stat().st_size > 0, f"{p} is empty"

# ---- Run report -------------------------------------------------------------
say("\nCoverage per fiscal year (ISINs with a value):")
say(fy.groupby("fiscal_year")[["revenue_eur", "leverage_pct", "esg_score", "co2_scope1_t"]]
    .count().to_string())
say("\nPanel firm-years with lagged controls (log revenue, leverage, sector):")
say(firm_year.assign(complete=firm_year[["log_revenue_lag", "leverage_lag", "branche"]]
                     .notna().all(axis=1))
    .groupby("year")["complete"].agg(["sum", "size"]).rename(
        columns={"sum": "complete", "size": "firm_years"}).to_string())
say(f"\nWrote {OUT_FY} ({len(fy)} rows)")
say(f"Wrote {OUT_STATIC} ({len(static)} rows)")
say(f"Wrote {OUT_FIRM_YEAR} ({len(firm_year)} rows)")
for n in notes:
    say("NOTE " + n)
if problems:
    say("\nCHECKS FAILED:\n  " + "\n  ".join(problems))
else:
    say("All checks passed.")
OUT_LOG.write_text("\n".join(log), encoding="utf-8")
sys.exit(1 if problems else 0)
