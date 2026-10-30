"""
9_1_quick_gap_by_year.py  --  PRELIMINARY look, not a paper result.
=====================================================================
Is the ESG-financial achievement gap of FY2024 also there in FY2023 and FY2025?
Data as coded on 30.10.2026: before the coders' corrections, MDAX FY2025 missing,
sample of each sheet as coded (index = coded index).

Reads:  1_data/processed/targets_panel.parquet  (from 2_1_load_targets.py)
Writes: 7_output/checks/9_1_quick_gap_by_year.txt
Check:  FY2024 reproduces SSRN Table 1 Panel A (ESG n=342, mean 115, achieved 80;
        financial n=356, mean 99, achieved 52).

Gap regressions (linear probability / OLS, SE clustered by firm):
  (i)  achieved ~ ESG + index FE            per year, as in the SSRN baseline without
                                            firm controls (only FY2024 has them)
  (ii) achieved ~ ESG + firm FE             per year: ESG vs financial targets of the
                                            SAME firm (within-firm gap)
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as cfg  # noqa: E402

OUT = cfg.OUTPUT / "checks" / "9_1_quick_gap_by_year.txt"
lines = []


def say(s=""):
    print(s)
    lines.append(str(s))


p = pd.read_parquet(cfg.DATA_PROCESSED / "targets_panel.parquet")
t = p[~p["no_targets_disclosed"] & p["is_ESG"].isin(["ESG", "Finanziell"])].copy()
t["esg"] = (t["is_ESG"] == "ESG").astype(int)
t["pct"] = t["achievement_share"] * 100
t["firm_id"] = t["isin"].fillna(t["firm"])
t["idx"] = t["index_coded"]
t["year_lbl"] = t["sheet"].map({"FY2023": "2023", "FY2024": "2024",
                                "FY2025_DAX": "2025", "FY2025_SDAX": "2025"})
say(f"Target rows used: {len(t)} (dropped {int((~p['no_targets_disclosed']).sum() - len(t))} "
    f"target rows without a valid is_ESG)")

# ---- 1. descriptives as in SSRN Table 1, by year and by year x index ----------------
def desc(g):
    return pd.Series({"N": len(g), "n": int(g["pct"].notna().sum()), "Mean": g["pct"].mean(),
                      "Median": g["pct"].median(), "Achieved in %": 100 * g["achievement_ind"].mean(),
                      "n_ind": int(g["achievement_ind"].notna().sum())})


tab = t.groupby(["year_lbl", "is_ESG"]).apply(desc, include_groups=False).round(0)
say("\n1. Achievement by year, ESG vs financial (as coded):")
say(tab.to_string())

s24 = tab.loc["2024"]
assert (s24.loc["ESG", ["n", "Mean", "Achieved in %"]].tolist() == [342, 115, 80]
        and s24.loc["Finanziell", ["n", "Mean", "Achieved in %"]].tolist() == [356, 99, 52]), \
    "FY2024 does not reproduce SSRN Table 1 Panel A"
say("   -> FY2024 reproduces SSRN Table 1 Panel A exactly.")

tab2 = t.groupby(["year_lbl", "idx", "is_ESG"]).apply(desc, include_groups=False).round(0)
say("\n2. By year and coded index:")
say(tab2[["N", "n", "Mean", "Achieved in %"]].to_string())

# ---- 2. gap regressions per year ----------------------------------------------------
def fit(formula, data):
    d = data.dropna(subset=[formula.split("~")[0].strip()])
    m = smf.ols(formula, data=d).fit(cov_type="cluster", cov_kwds={"groups": d["firm_id"]})
    return m.params["esg"], m.bse["esg"], m.pvalues["esg"], int(m.nobs), d["firm_id"].nunique()


say("\n3. ESG - financial gap (coefficient on ESG, SE clustered by firm):")
say(f"{'year':6}{'outcome':22}{'spec':16}{'gap':>8}{'se':>8}{'p':>8}{'obs':>6}{'firms':>7}")
for y, g in t.groupby("year_lbl"):
    for outcome, label, scale in [("achievement_ind", "achieved (share pts)", 100),
                                  ("pct", "intensity (% pts)", 1)]:
        for spec, rhs in [("index FE", "esg + C(idx)"), ("firm FE", "esg + C(firm_id)")]:
            b, se, pv, n, nf = fit(f"{outcome} ~ {rhs}", g)
            say(f"{y:6}{label:22}{spec:16}{b * scale:8.1f}{se * scale:8.1f}{pv:8.3f}{n:6}{nf:7}")

say("\nPRELIMINARY: data before the coders' corrections, MDAX FY2025 missing, FY2024 sample as "
    "in SSRN (start-of-2025 composition).")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"\nWrote {OUT}")
