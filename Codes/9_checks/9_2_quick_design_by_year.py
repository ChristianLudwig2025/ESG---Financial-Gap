"""
9_2_quick_design_by_year.py  --  PRELIMINARY look, not a paper result.
=======================================================================
The design analyses of the SSRN paper (Tables 3-7), per year and pooled, on the data as
coded on 30.10.2026 (before corrections, MDAX FY2025 missing, coded index).

Linear probability models (achieved, in share points) and OLS (intensity, in % points),
SE clustered by firm. Per year: index FE. Pooled 2023-2025: year x index FE, and firm x year
FE (comparison within the same firm and year). The SSRN paper uses Logit with firm controls;
signs and significance are compared, not magnitudes.

Reads:  1_data/processed/targets_panel.parquet
Writes: 7_output/checks/9_2_quick_design_by_year.txt
Check:  FY2024 Panel C of SSRN Table 1 (quantitative ESG n=232, mean 116, achieved 78;
        qualitative n=110, mean 112, achieved 83).
"""
import sys
from pathlib import Path

import pandas as pd
import statsmodels.formula.api as smf

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as cfg  # noqa: E402

OUT = cfg.OUTPUT / "checks" / "9_2_quick_design_by_year.txt"
lines = []


def say(s=""):
    print(s)
    lines.append(str(s))


p = pd.read_parquet(cfg.DATA_PROCESSED / "targets_panel.parquet")
t = p[~p["no_targets_disclosed"] & p["is_ESG"].isin(["ESG", "Finanziell"])].copy()
t["year_lbl"] = t["sheet"].str[2:6]
t["esg"] = (t["is_ESG"] == "ESG").astype(int)
t["quant"] = t["is_quantitative"].map({"Quantitativ": 1, "Qualitativ": 0})
t["lti"] = t["is_STI_or_LTI"].map({"LTI": 1, "STI": 0})
t["achieved"] = t["achievement_ind"] * 100
t["pct"] = t["achievement_share"] * 100
t["firm_id"] = t["isin"].fillna(t["firm"])
t["idx"] = t["index_coded"].fillna("none")
t["yidx"] = t["year_lbl"] + "_" + t["idx"]
t["fy"] = t["firm_id"] + "_" + t["year_lbl"]
t["cat"] = t["goal_category"].where(t["goal_category"].isin(["Input", "Output", "Outcome"]))
t["dom"] = t["goal_domain"].where(t["goal_domain"].isin(["E", "S", "G", "Accounting", "Market"]))
t["factor"] = t["integration"].map({"Additiv": 0, "Faktoriell": 1})
say(f"Target rows: {len(t)}. Combined domains (e.g. 'E,S,G') and integration other than "
    f"Additiv/Faktoriell are left out of the analyses that use them.")

# ---- descriptives: quantitative vs qualitative, as SSRN Table 1 Panel C ------------
def desc(g):
    return pd.Series({"N": len(g), "n": int(g["pct"].notna().sum()), "Mean": g["pct"].mean(),
                      "Achieved in %": g["achieved"].mean()})


say("\nA. Quantitative vs qualitative, by year (Table 1 Panel C):")
d = t.groupby(["year_lbl", "is_ESG", "is_quantitative"]).apply(desc, include_groups=False).round(0)
say(d.to_string())
c = d.loc[("2024", "ESG")]
assert c.loc["Quantitativ", ["n", "Mean", "Achieved in %"]].tolist() == [232, 116, 78] and \
    c.loc["Qualitativ", ["n", "Mean", "Achieved in %"]].tolist() == [110, 112, 83], \
    "FY2024 does not reproduce SSRN Table 1 Panel C"
say("   -> FY2024 reproduces SSRN Table 1 Panel C.")
say("\n   Share of ESG targets that are quantitative, by year:")
say((t[t.esg == 1].groupby("year_lbl")["quant"].mean() * 100).round(0).to_string())


# ---- regressions ----------------------------------------------------------------
def coefs(formula, data, terms):
    y = formula.split("~")[0].strip()
    dd = data.dropna(subset=[y] + [v for v in ["quant", "lti", "cat", "dom", "factor"] if v in formula])
    m = smf.ols(formula, data=dd).fit(cov_type="cluster", cov_kwds={"groups": dd["firm_id"]})
    out = []
    for k in terms:
        if k in m.params:
            b, pv = m.params[k], m.pvalues[k]
            st = "***" if pv < .01 else "**" if pv < .05 else "*" if pv < .1 else ""
            out.append(f"{b:7.1f}{st:<3}")
        else:
            out.append(f"{'--':>7}   ")
    return out, int(m.nobs)


SAMPLES = [("2023", "C(yidx)"), ("2024", "C(yidx)"), ("2025", "C(yidx)"),
           ("pooled", "C(yidx)"), ("pooled", "C(fy)")]
ANALYSES = [
    ("Table 3A: quantitative target (full sample)", "quant", None, ["quant"]),
    ("Table 3B: quantitative target (ESG only)", "quant", "esg == 1", ["quant"]),
    ("Table 3+: quantitative vs ESG (gap among quantitative targets)", "esg", "quant == 1", ["esg"]),
    ("Table 4A: input / output vs outcome (full)", "C(cat, Treatment('Outcome'))", None,
     ["C(cat, Treatment('Outcome'))[T.Input]", "C(cat, Treatment('Outcome'))[T.Output]"]),
    ("Table 4B: input / output vs outcome (ESG only)", "C(cat, Treatment('Outcome'))", "esg == 1",
     ["C(cat, Treatment('Outcome'))[T.Input]", "C(cat, Treatment('Outcome'))[T.Output]"]),
    ("Table 5: E / S / G / market vs accounting", "C(dom, Treatment('Accounting'))", None,
     [f"C(dom, Treatment('Accounting'))[T.{x}]" for x in ["E", "S", "G", "Market"]]),
    ("Table 6: ESG, LTI, ESG x LTI", "esg * lti", None, ["esg", "lti", "esg:lti"]),
    ("Table 7: ESG, factor-based, ESG x factor (additive/factor only)", "esg * factor", None,
     ["esg", "factor", "esg:factor"]),
]
for title, rhs, cond, terms in ANALYSES:
    say(f"\n{title}")
    labels = [k.split("[T.")[-1].rstrip("]") if "[T." in k else k for k in terms]
    for outcome, oname in [("achieved", "achieved (pts)"), ("pct", "intensity (pts)")]:
        say(f"  {oname:16}" + "".join(f"{lab:>10}" for lab in labels) + "     obs")
        for sample, fe in SAMPLES:
            g = t if sample == "pooled" else t[t.year_lbl == sample]
            if cond:
                g = g.query(cond)
            fe_lbl = "firm x year FE" if fe == "C(fy)" else "index FE"
            try:
                cs, n = coefs(f"{outcome} ~ {rhs} + {fe}", g, terms)
                say(f"    {sample:6} {fe_lbl:15}" + "".join(cs) + f"{n:6}")
            except Exception as e:  # a term without variation in a sample (e.g. no input targets)
                say(f"    {sample:6} {fe_lbl:15} not estimable: {type(e).__name__}")

say("\nPRELIMINARY: data before the coders' corrections, MDAX FY2025 missing, coded index, "
    "LPM/OLS instead of the paper's Logit, no firm controls.")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"\nWrote {OUT}")
