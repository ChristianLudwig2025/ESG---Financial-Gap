"""
2_0_download_index_members.py
=============================
Downloads the members of DAX, MDAX and SDAX at the start of 2023, 2024 and 2025 from
Eikon, with ISIN and name. This is the reference list the loaders check the hand-coded
target data against (sample = all firms in the index at the start of the year).
Deutsche Boerse lists are the primary source; this download is the cross-check and
provides the ISINs.

Run by hand, at a machine where Eikon / Workspace is running:
    .venv/Scripts/python.exe Codes/2_build/2_0_download_index_members.py

Reads:  Eikon API; EIKON_API_KEY from the repo's .env (never committed)
Writes: Codes/1_data/raw/index_members/index_members_eikon.csv  (licensed, untracked)
        Codes/1_data/raw/index_members/index_members_eikon_log.txt
Check:  exactly 40 / 50 / 70 members per index and year, every member has an ISIN,
        no firm in two indices in the same year.
"""
import os
import sys
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
from config import DATA_RAW, REPO  # noqa: E402

YEARS = [2023, 2024, 2025]
INDICES = {"DAX": (".GDAXI", 40), "MDAX": (".MDAXI", 50), "SDAX": (".SDAXI", 70)}
# Membership "at the start of the year" = composition on the first trading day.
# A second date at the end of the previous year is fetched as a check: index changes
# take effect on trading days, so both dates should give the same list.
def dates_for(year):
    return {"start": f"{year}-01-02", "check": f"{year - 1}-12-30"}

OUT_DIR = DATA_RAW / "index_members"
OUT_CSV = OUT_DIR / "index_members_eikon.csv"
OUT_LOG = OUT_DIR / "index_members_eikon_log.txt"

# ---- Eikon setup ------------------------------------------------------------
load_dotenv(REPO / ".env")
key = os.getenv("EIKON_API_KEY") or os.getenv("EIKON_KEY")
if not key:
    sys.exit(f"No EIKON_API_KEY found. Put the line EIKON_API_KEY=... into {REPO / '.env'}")
import eikon as ek  # noqa: E402

ek.set_app_key(key)
log = []


def say(msg):
    print(msg)
    log.append(msg)


def members(index_ric, date):
    """Constituent RICs of an index on a date. Two request styles are tried; the
    count assertion below decides whether the result is usable."""
    df, err = ek.get_data(index_ric, ["TR.IndexConstituentRIC", "TR.IndexConstituentName"],
                          {"SDate": date})
    if df is not None and "Constituent RIC" in df.columns and df["Constituent RIC"].notna().sum() > 0:
        out = df.rename(columns={"Constituent RIC": "ric", "Constituent Name": "name_eikon"})
        return out[["ric", "name_eikon"]].dropna(subset=["ric"]), "TR.IndexConstituentRIC"
    say(f"   first request style empty for {index_ric} {date} (error: {err}); trying chain")
    df, err = ek.get_data(f"0#{index_ric}({date.replace('-', '')})", ["TR.CommonName"])
    if df is None or df.empty:
        raise RuntimeError(f"No constituents for {index_ric} on {date}: {err}")
    out = df.rename(columns={"Instrument": "ric", "Company Common Name": "name_eikon"})
    return out[["ric", "name_eikon"]].dropna(subset=["ric"]), "chain"


# ---- Download ---------------------------------------------------------------
rows = []
for year in YEARS:
    for idx, (ric, expected) in INDICES.items():
        got = {}
        for which, date in dates_for(year).items():
            m, style = members(ric, date)
            got[which] = m
            say(f"{year} {idx} {which} {date}: {len(m)} members (style: {style})")
        start, check = set(got["start"]["ric"]), set(got["check"]["ric"])
        if start != check:
            say(f"   NOTE {year} {idx}: lists differ between the two dates. "
                f"only on {dates_for(year)['start']}: {sorted(start - check)}; "
                f"only on {dates_for(year)['check']}: {sorted(check - start)}")
        m = got["start"].assign(year=year, index=idx, index_ric=ric,
                                stichtag=dates_for(year)["start"])
        rows.append(m)

members_df = pd.concat(rows, ignore_index=True)

# ISIN and current common name per RIC (RICs of delisted firms keep their history)
ids, err = ek.get_data(sorted(members_df["ric"].unique()), ["TR.ISIN", "TR.CommonName"])
ids = ids.rename(columns={"Instrument": "ric", "ISIN": "isin", "Company Common Name": "name_common"})
assert ids["ric"].is_unique, "ISIN lookup returned duplicated RICs"
n_before = len(members_df)
members_df = members_df.merge(ids, on="ric", how="left", validate="m:1")
assert len(members_df) == n_before, "ISIN merge changed the row count"

# ---- Checks (decided before the run: index sizes are fixed by the index rules) ----
problems = []
for (year, idx), g in members_df.groupby(["year", "index"]):
    expected = INDICES[idx][1]
    if len(g) != expected:
        problems.append(f"{year} {idx}: {len(g)} members, expected {expected}")
no_isin = members_df[members_df["isin"].isna() | (members_df["isin"].astype(str).str.len() != 12)]
if len(no_isin):
    problems.append(f"{len(no_isin)} members without a valid ISIN: {no_isin['ric'].tolist()}")
dup = members_df.groupby(["year", "isin"])["index"].nunique()
if (dup > 1).any():
    problems.append(f"firms in two indices in the same year: {dup[dup > 1].index.tolist()}")

OUT_DIR.mkdir(parents=True, exist_ok=True)
members_df = members_df[["year", "stichtag", "index", "index_ric", "ric", "isin",
                         "name_eikon", "name_common"]].sort_values(["year", "index", "name_common"])
members_df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")

# ---- Run report -------------------------------------------------------------
say("\nMembers per year and index:")
say(members_df.groupby(["year", "index"]).size().unstack().to_string())
say(f"\nWrote {OUT_CSV} ({len(members_df)} rows)")
if problems:
    say("\nCHECKS FAILED:\n  " + "\n  ".join(problems))
else:
    say("All checks passed: 40/50/70 members per year, all with ISIN, no firm in two indices.")
OUT_LOG.write_text("\n".join(log), encoding="utf-8")
sys.exit(1 if problems else 0)
