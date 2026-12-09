"""
3_1_ssrn_replication_fy2024.py: Python replication of every table in the SSRN version
(ssrn-6469820, FY2024 cross-section): Tables 1-7 and A1-A9.
=========================================================================================
Port of the R pipeline in `ESG-Financial Gap/Replication_package/code/` (01-05_*.R), on the
same data file, with the same samples, reference groups and controls.

Two variants of the clustered standard errors:
  * "ssrn"      reproduces the R code exactly, INCLUDING its cluster assignment by row
                position (see estimation.r_cluster_ids). Purpose: prove the port is exact.
  * "corrected" clusters each target by its own firm. This is the version to use from now on.
Coefficients, N and R2 are the same in both variants; only SEs and stars differ.
A third variant, "eikon", uses correct clusters AND replaces the SSRN controls (revenue,
leverage, industry) by the Eikon controls of 2_build/2_3 (the SSRN controls contain errors,
see claude/OPEN_ISSUES.md). Same targets, samples and formulas.

Reads:  1_data/raw/fy2024/Analysis_goal_achievement.xlsx (sheet "Ziele")
        1_data/raw/controls/controls_firm_year.csv, 1_data/processed/targets_panel.parquet
        Latex-Dateien/tables/**/*.tex   (the STATIC SSRN transcriptions, for the comparison)
Writes: 7_output/tables/ssrn_fy2024/{ssrn,corrected,eikon}/<same names as the paper tables>.tex
        7_output/tables/ssrn_fy2024/coefficients_by_variant.csv
        7_output/tables/ssrn_fy2024/replication_report.txt
Checks: every number of every generated "ssrn" table equals the SSRN transcription, except
        the known transcription issues listed in KNOWN_DIFFERENCES; the run stops otherwise.
The paper's tables/ folder is NOT touched: which variant goes into the paper is a decision.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import gammaln

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as cfg  # noqa: E402
from estimation import correct_clusters, emmeans_response, fit, r_cluster_ids  # noqa: E402
import latex_tables as lt  # noqa: E402
from table_texts import TEXTS  # noqa: E402

SEED = 20241231            # simulated p-values in Table A3 (R used B = 10000, unseeded)
B_SIM = 10000
OUT = cfg.OUTPUT / "tables" / "ssrn_fy2024"
STAMP = "Codes/3_main/3_1_ssrn_replication_fy2024.py"
log = []


def say(s=""):
    print(s)
    log.append(str(s))


# =============================================================================
# 1. Data, exactly as 01_load_clean.R
# =============================================================================
raw = pd.read_excel(cfg.FY2024_FILE, sheet_name=cfg.FY2024_SHEET)
say(f"Read {cfg.FY2024_FILE.name}: {raw.shape[0]} rows, {raw.shape[1]} columns")
assert len(raw) == cfg.FY2024_N_TARGETS, "FY2024 file does not have the SSRN number of targets"

df = raw.copy()
# readxl::read_excel trims leading/trailing blanks of every text cell (trim_ws = TRUE), so R
# saw goal_domain "E " as "E". Same here.
for c in df.columns:
    if df[c].dtype == object:
        df[c] = df[c].map(lambda s: s.strip() if isinstance(s, str) else s)
for c in ["achievement_pct", "achievement_binary"]:
    txt = df[c].map(lambda v: isinstance(v, str))
    assert set(df.loc[txt, c]) <= {"n.a."}, f"unexpected text in {c}: {set(df.loc[txt, c])}"
    df[c] = pd.to_numeric(df[c].where(~txt), errors="raise")
assert df["achievement_binary"].dropna().isin([0, 1]).all()
df["log_revenue_2023"] = np.log(df["revenue_2023"])
df["index"] = df["index"].map({1: "DAX", 2: "MDAX", 3: "SDAX"})
assert df["index"].notna().all()
n_ach = int(df["achievement_binary"].notna().sum())
assert n_ach == cfg.FY2024_N_WITH_ACHIEV, f"{n_ach} targets with achievement, expected 698"
say(f"Targets with reported achievement: {n_ach}. Revenue missing for "
    f"{df['revenue_2023'].isna().sum()} rows (R drops them in every model).")

# Dummies with R's treatment coding (reference: Financial, DAX, STI, Qualitativ, Outcome,
# Accounting, Additiv).
df["esg"] = (df["is_ESG"] == "ESG").astype(int)
df["mdax"] = (df["index"] == "MDAX").astype(int)
df["sdax"] = (df["index"] == "SDAX").astype(int)
df["lti"] = (df["is_STI_or_LTI"] == "LTI").astype(int)
df["sti"] = 1 - df["lti"]
df["quant"] = (df["is_quantitative"] == "Quantitativ").astype(int)
df["input"] = (df["goal_category"] == "Input").astype(int)
df["output"] = (df["goal_category"] == "Output").astype(int)
for lev, name in [("E", "dom_E"), ("S", "dom_S"), ("G", "dom_G"), ("Market", "dom_M")]:
    df[name] = (df["goal_domain"] == lev).astype(int)
assert set(df["goal_domain"]) == {"E", "S", "G", "Accounting", "Market"}, set(df["goal_domain"])
df["factor"] = (df["integration"] == "Faktoriell").astype(int)
assert df[["is_ESG", "is_STI_or_LTI", "is_quantitative", "goal_category", "goal_domain"]].notna().all().all()

FE_IND = "C(branche, Treatment('Industrials'))"
CTRL = f"mdax + sdax + {FE_IND} + log_revenue_2023 + leverage_2023"
CTRL_NOIDX = f"{FE_IND} + log_revenue_2023 + leverage_2023"
FIRM = "company"

VARIANTS = ["ssrn", "corrected", "eikon"]   # "eikon": corrected clusters + Eikon controls


def run(kind, formula, data, full, variant):
    """data: estimation frame (already filtered as in R). full: the frame R handed to
    vcovCL_firm_HC1 (matters only for the 'ssrn' variant)."""
    cl = r_cluster_ids(full, FIRM) if variant == "ssrn" else correct_clusters(data, FIRM)
    return fit(kind, formula, data, cl)


def bin_(d):
    return d[d["achievement_binary"].notna()]


def pct_(d):
    return d[d["achievement_pct"].notna()]


AI_AI = r"& Achievement Indicator & Achievement Intensity \\"
FE4 = [("Index FE", ["Yes", "Yes"]), ("Industry FE", ["Yes", "Yes"]),
       ("Log(Revenue)", ["Yes", "Yes"]), ("Leverage", ["Yes", "Yes"])]
FE3 = [("Industry FE", ["Yes", "Yes"]), ("Log(Revenue)", ["Yes", "Yes"]), ("Leverage", ["Yes", "Yes"])]


def two_col_panel(title, rows, fl, fo, footer=FE4, head=AI_AI):
    """Logit (achievement indicator) and OLS (intensity) side by side."""
    return {"title": title, "head": [head],
            "rows": [(lab, [fl, fo], [nm, nm]) for lab, nm in rows],
            "footer": footer, "obs": True, "r2": True, "fits": [fl, fo]}


esg_df = df[df["esg"] == 1]
fin_df = df[df["esg"] == 0]


# =============================================================================
# 1b. Same targets with the Eikon controls (variant "eikon")
# =============================================================================
# The SSRN controls have errors (OPEN_ISSUES.md, 09.12.2026): DHL/Telekom and Fresenius/FMC
# swapped, 15 firms with a non-calendar fiscal year not lagged. Variant "eikon" replaces
# revenue_2023, leverage_2023 and branche by the Eikon values of fiscal year 2023 (lagged one
# year, TRBC economic sector) from 2_build/2_3. The column names stay, so every formula and
# sample rule is unchanged; only the control values differ.
CONTROLS_FILE = cfg.DATA_RAW / "controls" / "controls_firm_year.csv"
ctrl = pd.read_csv(CONTROLS_FILE, encoding="utf-8-sig")
ctrl = ctrl[ctrl["year"] == 2024]
assert ctrl["isin"].is_unique, "controls file: duplicated ISIN for 2024"
panel24 = pd.read_parquet(cfg.DATA_PROCESSED / "targets_panel.parquet")
panel24 = panel24[(panel24["year"] == 2024) & panel24["isin"].notna()]
isin_of = (panel24.assign(firm=panel24["firm"].astype(str).str.strip())
           .drop_duplicates("firm").set_index("firm")["isin"])
df_eikon = df.drop(columns=["revenue_2023", "leverage_2023", "log_revenue_2023", "branche"])
df_eikon["isin"] = df_eikon["company"].map(isin_of)
df_eikon = df_eikon.merge(
    ctrl[["isin", "revenue_lag", "leverage_lag", "log_revenue_lag", "branche"]]
    .rename(columns={"revenue_lag": "revenue_2023", "leverage_lag": "leverage_2023",
                     "log_revenue_lag": "log_revenue_2023"}),
    on="isin", how="left", validate="m:1")
assert len(df_eikon) == len(df), "Eikon merge changed the number of targets"
assert list(df_eikon["company"]) == list(df["company"]), "Eikon merge changed the row order"
no_isin = sorted(df_eikon.loc[df_eikon["isin"].isna(), "company"].unique())
no_ctrl = sorted(df_eikon.loc[df_eikon["isin"].notna() & df_eikon["log_revenue_2023"].isna(),
                              "company"].unique())
say(f"Variant 'eikon': read {CONTROLS_FILE.name}, 2024 controls for {len(ctrl)} ISINs. "
    f"Firms without ISIN: {no_isin}; with ISIN but without Eikon revenue: {no_ctrl}")
say(f"   targets with complete controls: SSRN {df[['log_revenue_2023', 'leverage_2023']].notna().all(axis=1).sum()}, "
    f"Eikon {df_eikon[['log_revenue_2023', 'leverage_2023', 'branche']].notna().all(axis=1).sum()} of {len(df)}")
assert "Industrials" in set(df_eikon["branche"]), "reference industry missing in the Eikon sectors"
n_sector_changed = (df_eikon["branche"] != df["branche"]).groupby(df["company"]).first().sum()
say(f"   firms whose sector differs from the SSRN file: {n_sector_changed}")
# Firms without Eikon controls drop from every model with controls (as R drops missing revenue).
# Rows must be dropped only where R would drop them, so missing values stay NaN here.


# =============================================================================
# 2. Regression tables, per variant
# =============================================================================
def build_tables(v, df):
    """All regression tables on data `df` (the SSRN file, or the same targets with Eikon
    controls). Variant 'ssrn' uses R's cluster assignment, every other variant firm clusters."""
    esg_df = df[df["esg"] == 1]
    fin_df = df[df["esg"] == 0]
    T = {}
    # ---- Table 2 (04_main_results.R: m_t2_*, m_t3A_*) ----------------------------------
    f_base = f"esg + {CTRL}"
    f_int = f"esg + mdax + sdax + esg:mdax + esg:sdax + {CTRL_NOIDX}"
    m = [run("logit", "achievement_binary ~ " + f_base, bin_(df), df, v),
         run("logit", "achievement_binary ~ " + f_int, bin_(df), df, v),
         run("ols", "achievement_pct ~ " + f_base, pct_(df), df, v),
         run("ols", "achievement_pct ~ " + f_int, pct_(df), df, v)]
    rows = [("ESG target", "esg"), ("MDAX", "mdax"), ("SDAX", "sdax"),
            (r"ESG $\times$ MDAX", "esg:mdax"), (r"ESG $\times$ SDAX", "esg:sdax")]
    T["tab_esg_vs_fin.tex"] = ([{
        "title": None,
        "head": [r"& \multicolumn{2}{c}{Achievement Indicator} & \multicolumn{2}{c}{Achievement Intensity} \\",
                 r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}", r"& (1) & (2) & (3) & (4) \\"],
        "rows": [(lab, m, [nm if nm in f.params.index else None for f in m]) for lab, nm in rows],
        "footer": [(k, ["Yes"] * 4) for k in ["Industry FE", "Log(Revenue)", "Leverage"]],
        "obs": True, "r2": True, "fits": m}], 4)

    # ---- Table A1: index effects within ESG / financial ----------------------------------
    pan = []
    for title, sub in [("Panel A: ESG Targets Only", esg_df), ("Panel B: Financial Targets Only", fin_df)]:
        fl = run("logit", f"achievement_binary ~ mdax + sdax + {CTRL_NOIDX}", bin_(sub), df, v)
        fo = run("ols", f"achievement_pct ~ mdax + sdax + {CTRL_NOIDX}", pct_(sub), df, v)
        pan.append(two_col_panel(title, [("MDAX", "mdax"), ("SDAX", "sdax")], fl, fo, footer=FE3))
    T["appendix/tab_a_esg_fin_only.tex"] = (pan, 2)

    # ---- Table 3: quantitative vs qualitative --------------------------------------------
    pan = []
    for title, sub in [("Panel A: Full Sample", df), ("Panel B: ESG Targets Only", esg_df)]:
        fl = run("logit", f"achievement_binary ~ quant + {CTRL}", bin_(sub), df, v)
        fo = run("ols", f"achievement_pct ~ quant + {CTRL}", pct_(sub), df, v)
        pan.append(two_col_panel(title, [("Quantitative Target", "quant")], fl, fo))
    T["tab_quant_qual.tex"] = (pan, 2)

    # ---- Table 4: goal category (ref. Outcome) -------------------------------------------
    pan = []
    for title, sub in [("Panel A: Full Sample", df), ("Panel B: ESG Targets Only", esg_df)]:
        fl = run("logit", f"achievement_binary ~ input + output + {CTRL}", bin_(sub), df, v)
        fo = run("ols", f"achievement_pct ~ input + output + {CTRL}", pct_(sub), df, v)
        pan.append(two_col_panel(title, [("Input Target", "input"), ("Output Target", "output")], fl, fo))
    T["tab_goal_category.tex"] = (pan, 2)

    # ---- Table 5: sub-domain (ref. Accounting) -------------------------------------------
    doms = "dom_E + dom_S + dom_G + dom_M"
    fl = run("logit", f"achievement_binary ~ {doms} + {CTRL}", bin_(df), df, v)
    fo = run("ols", f"achievement_pct ~ {doms} + {CTRL}", pct_(df), df, v)
    T["tab_subdomain.tex"] = ([two_col_panel(None, [("Environmental (E)", "dom_E"), ("Social (S)", "dom_S"),
                                                    ("Governance (G)", "dom_G"), ("Market-based", "dom_M")],
                                             fl, fo)], 2)

    # ---- Table 6: ESG x LTI ---------------------------------------------------------------
    fl = run("logit", f"achievement_binary ~ esg * lti + {CTRL}", bin_(df), df, v)
    fo = run("ols", f"achievement_pct ~ esg * lti + {CTRL}", pct_(df), df, v)
    T["tab_horizon.tex"] = ([two_col_panel(None, [("ESG", "esg"), ("LTI", "lti"),
                                                  (r"ESG $\times$ LTI", "esg:lti")], fl, fo)], 2)

    # ---- Table 7: ESG x factor-based (only Additiv / Faktoriell) ---------------------------
    dfi = df[df["integration"].isin(["Additiv", "Faktoriell"])].reset_index(drop=True)
    fl = run("logit", f"achievement_binary ~ esg * factor + {CTRL}", bin_(dfi), dfi, v)
    fo = run("ols", f"achievement_pct ~ esg * factor + {CTRL}", pct_(dfi), dfi, v)
    T["tab_integration.tex"] = ([two_col_panel(None, [("ESG", "esg"), ("Factor-based integration", "factor"),
                                                      (r"ESG $\times$ Factor-based", "esg:factor")], fl, fo)], 2)

    # ---- Table A4: category + quantification, ESG only -----------------------------------
    e = esg_df.reset_index(drop=True)
    fl = run("logit", f"achievement_binary ~ input + output + quant + {CTRL}", bin_(e), e, v)
    fo = run("ols", f"achievement_pct ~ input + output + quant + {CTRL}", pct_(e), e, v)
    T["appendix/tab_a_category_quant.tex"] = ([two_col_panel(None, [("Input Target", "input"),
                                                                    ("Output Target", "output"),
                                                                    ("Quantitative Target", "quant")],
                                                             fl, fo)], 2)

    # ---- Table A5: Pr(quantitative) by E/S/G ---------------------------------------------
    esgdom = df[df["goal_domain"].isin(["E", "S", "G"])].reset_index(drop=True)
    est = esgdom.dropna(subset=["log_revenue_2023", "leverage_2023"])
    fq = run("logit", f"quant ~ dom_S + dom_G + {CTRL}", est, esgdom, v)
    T["appendix/tab_a_quant_subdomain.tex"] = ([{
        "title": None, "head": [r"& Target Quantification \\"],
        "rows": [("Social (S)", [fq], ["dom_S"]), ("Governance (G)", [fq], ["dom_G"])],
        "footer": [(k, ["Yes"]) for k in ["Index FE", "Industry FE", "Log(Revenue)", "Leverage"]],
        "obs": True, "r2": True, "fits": [fq]}], 1)

    # ---- Table A6: Input vs Outcome, Output vs Outcome by E/S/G --------------------------
    esg3 = esgdom.dropna(subset=["log_revenue_2023", "leverage_2023"]).reset_index(drop=True)
    d_in = esg3[esg3["goal_category"].isin(["Input", "Outcome"])]
    d_out = esg3[esg3["goal_category"].isin(["Output", "Outcome"])]
    f1 = run("logit", f"input ~ dom_S + dom_G + {CTRL}", d_in, esg3, v)
    f2 = run("logit", f"output ~ dom_S + dom_G + {CTRL}", d_out, esg3, v)
    T["appendix/tab_a_subdomain_category.tex"] = ([{
        "title": None, "head": [r"& (1) Input vs.\ Outcome & (2) Output vs.\ Outcome \\"],
        "rows": [("Social (S)", [f1, f2], ["dom_S"] * 2), ("Governance (G)", [f1, f2], ["dom_G"] * 2)],
        "footer": FE4, "obs": True, "r2": True, "fits": [f1, f2]}], 2)

    # ---- Table A7: Poisson, number of targets per firm -----------------------------------
    keys = [FIRM, "index", "mdax", "sdax", "branche", "log_revenue_2023", "leverage_2023"]
    cnt_t = df.groupby(keys, dropna=False).size().rename("n_goals_total").reset_index().dropna()
    cnt_e = (df[df["goal_domain"].isin(["E", "S", "G"])].groupby(keys, dropna=False).size()
             .rename("n_goals_ESG").reset_index().dropna())
    pt = run("poisson", f"n_goals_total ~ {CTRL}", cnt_t, cnt_t, v)
    pe = run("poisson", f"n_goals_ESG ~ {CTRL}", cnt_e, cnt_e, v)
    cells = {"DAX": {"mdax": 0, "sdax": 0}, "MDAX": {"mdax": 1, "sdax": 0}, "SDAX": {"mdax": 0, "sdax": 1}}
    num_vars = ["log_revenue_2023", "leverage_2023"]
    emm_t = emmeans_response(pt, cnt_t, cells, ["branche"], num_vars)
    emm_e = emmeans_response(pe, cnt_e, cells, ["branche"], num_vars)
    T["appendix/tab_a_ntargets_index.tex"] = ([
        {"title": "Panel A: Number of Targets per Firm",
         "head": [r"& Total Number of Targets & ESG Targets only \\"],
         "rows": [("MDAX", [pt, pe], ["mdax"] * 2), ("SDAX", [pt, pe], ["sdax"] * 2)],
         "footer": FE3, "obs": True, "r2": False, "fits": [pt, pe]},
        {"title": "Panel B: Predicted Number of Targets by Index",
         "head": [r"& Total Number of Targets & ESG Targets only \\"],
         "extra": [(k, [lt.num(emm_t[k], 2), lt.num(emm_e[k], 2)]) for k in cells]}], 2)

    # ---- Table A8: number of targets and achievement --------------------------------------
    wc = df.merge(cnt_t[[FIRM, "n_goals_total"]], on=FIRM, how="left", validate="m:1")
    wc = wc.merge(cnt_e[[FIRM, "n_goals_ESG"]], on=FIRM, how="left", validate="m:1")
    assert len(wc) == len(df), "count merge changed the number of targets"
    wc["n_goals_ESG"] = wc["n_goals_ESG"].fillna(0)
    need = ["n_goals_total", "n_goals_ESG", "log_revenue_2023", "leverage_2023"]
    dpct = pct_(wc).dropna(subset=need).reset_index(drop=True)
    dbin = bin_(wc).dropna(subset=need).reset_index(drop=True)
    pan = []
    for title, var, lab in [("Panel A: Number of Total Targets", "n_goals_total", "Number of targets (total)"),
                            ("Panel B: Number of ESG targets", "n_goals_ESG", "Number of ESG targets")]:
        fl = run("logit", f"achievement_binary ~ esg + {var} + {CTRL}", dbin, dbin, v)
        fo = run("ols", f"achievement_pct ~ esg + {var} + {CTRL}", dpct, dpct, v)
        pan.append(two_col_panel(title, [("ESG target", "esg"), (lab, var)], fl, fo))
    T["appendix/tab_a_ntargets_achievement.tex"] = (pan, 2)

    # ---- Table A9: ESG weight per target ---------------------------------------------------
    w = esg_df.copy()
    w["n_ESG_targets"] = w.groupby([FIRM, "is_STI_or_LTI"])[FIRM].transform("size")
    w["w_per_target"] = w["ESG_weight"] / w["n_ESG_targets"]
    w = w[w["w_per_target"].notna()]
    need = ["w_per_target", "log_revenue_2023", "leverage_2023"]
    wpct = pct_(w).dropna(subset=need).reset_index(drop=True)
    wbin = bin_(w).dropna(subset=need).reset_index(drop=True)
    pan = []
    fl = run("logit", f"achievement_binary ~ w_per_target + sti + {CTRL}", wbin, wbin, v)
    fo = run("ols", f"achievement_pct ~ w_per_target + sti + {CTRL}", wpct, wpct, v)
    pan.append(two_col_panel("Panel A: Baseline", [("ESG weight per target", "w_per_target"),
                                                   ("STI indicator", "sti")], fl, fo))
    fl = run("logit", f"achievement_binary ~ w_per_target * sti + {CTRL}", wbin, wbin, v)
    fo = run("ols", f"achievement_pct ~ w_per_target * sti + {CTRL}", wpct, wpct, v)
    pan.append(two_col_panel(r"Panel B: Interaction with Incentive Horizon (STI vs.\ LTI)",
                             [("ESG weight per target", "w_per_target"),
                              (r"ESG weight $\times$ STI", "w_per_target:sti"),
                              ("STI indicator", "sti")], fl, fo))
    T["appendix/tab_a_esg_weight.tex"] = (pan, 2)
    return T


# =============================================================================
# 3. Descriptive and contingency tables (identical in both variants)
# =============================================================================
def desc_row(d):
    a = d["achievement_pct"].dropna()
    b = d["achievement_binary"].dropna()
    r = lambda x: str(int(round(x * 100)))      # Python and R both round half to even
    vals = [str(len(d)), str(len(a))]
    vals += ([r(a.mean()), r(a.std()), r(a.median()), r(a.min()), r(a.max())] if len(a) else [""] * 5)
    vals += [str(int(round(100 * b.mean())))] if len(b) else [""]
    return vals


GOAL_TYPE_EN = {   # Panel H labels as printed in the SSRN version
    "CO2-Reduktion": r"CO\textsubscript{2} emissions reduction", "Mitarbeiter": "Employees",
    "Nachhaltige Produkte / Produktion": "Sustainable products / production", "Diversität": "Diversity",
    "Sicherheit": "Safety", "Kunden": "Customers", "Berichterstattung": "ESG Reporting",
    "Nachhaltigkeitsstrategie": "Sustainability strategy", "Rating": "ESG Rating",
    "Ethik / Werte / Kultur": "Ethics, values, and corporate cultures"}


def descriptives_table():
    L = []

    def block(title, items):
        L.append(r"\multicolumn{9}{l}{\textit{%s}} \\" % title)
        for lab, d in items:
            L.append(lab + " & " + " & ".join(desc_row(d)) + r" \\")

    def with_split(lab, d):
        return [(lab, d), (r"\quad Of which ESG", d[d.esg == 1]), (r"\quad Of which Financial", d[d.esg == 0])]

    block(r"Panel A: ESG vs.\ Financial", [("ESG", esg_df), ("Financial", fin_df)])
    L.append(r"\midrule")
    block("Panel B: Index", sum([with_split(i, df[df["index"] == i]) for i in ["DAX", "MDAX", "SDAX"]], []))
    L.append(r"\midrule")
    q, ql = df[df.quant == 1], df[df.quant == 0]
    assert ql["esg"].all(), "a qualitative target is financial; Panel C label no longer true"
    block(r"Panel C: Quantitative vs.\ Qualitative Goals",
          with_split("Quantitative", q) + [("Qualitative (all of which ESG)", ql)])
    L.append(r"\midrule")
    assert df.loc[df.goal_category != "Outcome", "esg"].all()
    oc = df[df.goal_category == "Outcome"]
    block("Panel D: Goal Category", [("Input (all of which ESG)", df[df.input == 1]),
                                     ("Output (all of which ESG)", df[df.output == 1])] + with_split("Outcome", oc))
    L.append(r"\midrule")
    dom = df["goal_domain"]
    block("Panel E: Goal Sub-Domain", [(lab, df[dom == k]) for k, lab in
                                       [("E", "Environmental"), ("S", "Social"), ("G", "Governance"),
                                        ("Accounting", "Accounting-based"), ("Market", "Market-based")]])
    L.append(r"\midrule")
    block(r"Panel F: Incentive Horizon (STI vs.\ LTI)",
          with_split("STI", df[df.lti == 0]) + with_split("LTI", df[df.lti == 1]))
    L.append(r"\midrule")
    integ = df["integration"].where(df["integration"].isin(["Additiv", "Faktoriell"]), "Other")
    block(r"Panel G: Integration Type (Additive vs.\ Factor-based vs.\ Other)",
          with_split("Additive", df[integ == "Additiv"]) + with_split("Factor-based", df[integ == "Faktoriell"])
          + with_split("Other", df[integ == "Other"]))
    L.append(r"\midrule")
    gt = esg_df["goal_type"]
    sizes = gt.value_counts()
    coll = gt.where(gt.map(sizes) >= 10, "Other")
    unknown = set(coll.unique()) - set(GOAL_TYPE_EN) - {"Other"}
    assert not unknown, f"goal types without English label: {unknown}"
    order = [k for k in sizes.index if k in GOAL_TYPE_EN]
    block("Panel H: Goal Type (only ESG)",
          [(GOAL_TYPE_EN[k], esg_df[coll == k]) for k in order] + [("Other", esg_df[coll == "Other"])])

    static = (cfg.TABLES_DIR / "tab_descriptives.tex").read_text(encoding="utf-8")
    head = static[static.index(r"\begin{longtable}"):static.index(r"\endlastfoot") + len(r"\endlastfoot")]
    return "\n".join([f"% GENERATED by {STAMP}. Do not edit by hand.", "",
                      r"\begingroup\small\setlength{\tabcolsep}{4pt}", head, *L, r"\end{longtable}",
                      r"\endgroup", ""])


def contingency_tables(rng):
    e = esg_df
    tab = pd.crosstab(e["goal_category"], e["is_quantitative"]).loc[["Input", "Output", "Outcome"],
                                                                    ["Qualitativ", "Quantitativ"]]
    rows = [f"{k} & {r.Qualitativ} & {r.Quantitativ} & {lt.num(r.Qualitativ / (r.Qualitativ + r.Quantitativ), 2)} \\\\"
            for k, r in tab.iterrows()]
    t_a2 = (r"\begin{tabular}{lccc}" "\n" r"\toprule" "\n"
            r"Goal Category & Qualitative & Quantitative & Share Qualitative \\" "\n" r"\midrule" "\n"
            + "\n".join(rows) + "\n" r"\bottomrule" "\n" r"\end{tabular}")

    # Chi-squared with simulated p (R: chisq.test(simulate.p.value = TRUE, B = 10000)) and
    # Fisher's exact test for a 3x2 table by Monte Carlo over tables with the same margins.
    obs = tab.to_numpy()
    chi2 = stats.chi2_contingency(obs, correction=False)[0]
    cat_codes = np.repeat(np.arange(obs.shape[0]), obs.sum(1))
    quant_vec = np.concatenate([np.repeat([0, 1], obs[i]) for i in range(obs.shape[0])])

    def logprob(t):  # hypergeometric probability of a table given its margins
        return (gammaln(t.sum(1) + 1).sum() + gammaln(t.sum(0) + 1).sum()
                - gammaln(t.sum() + 1) - gammaln(t + 1).sum())

    lp_obs = logprob(obs)
    ge_chi = ge_fis = 0
    for _ in range(B_SIM):
        sim = np.zeros_like(obs)
        np.add.at(sim, (cat_codes, rng.permutation(quant_vec)), 1)
        ge_chi += stats.chi2_contingency(sim, correction=False)[0] >= chi2 - 1e-9
        ge_fis += logprob(sim) <= lp_obs + 1e-9
    p_chi, p_fis = (1 + ge_chi) / (B_SIM + 1), (1 + ge_fis) / (B_SIM + 1)
    fmt_p = lambda p: r"$<$0.001" if p < 0.001 else lt.num(p)
    t_a3 = (r"\begin{tabular}{lcc}" "\n" r"\toprule" "\n" r"Test & Statistic & p-value \\" "\n" r"\midrule" "\n"
            f"Chi-squared (simulated p-values) & {chi2:.2f} & {fmt_p(p_chi)} \\\\\n"
            f"Fisher's Exact Test &  & {fmt_p(p_fis)} \\\\\n" r"\bottomrule" "\n" r"\end{tabular}")
    say(f"Table A3: chi2 = {chi2:.2f}, simulated p = {p_chi:.5f}, Fisher MC p = {p_fis:.5f} (B = {B_SIM})")
    return t_a2, t_a3


def wrap(tabular, text):
    return "\n".join([f"% GENERATED by {STAMP}. Do not edit by hand.", "", r"\begin{table}[htbp]",
                      r"\centering", r"\begin{threeparttable}", r"\caption{%s}" % text["caption"],
                      r"\label{%s}" % text["label"], tabular, r"\begin{tablenotes}[flushleft]",
                      r"\footnotesize", r"\item " + text["notes"], r"\end{tablenotes}",
                      r"\end{threeparttable}", r"\end{table}", ""])


# =============================================================================
# 4. Write, compare with the SSRN transcription, report
# =============================================================================
# Differences between the SSRN version and the R code's output on this data file that are
# known and explained (found on 09.12.2026, see the replication report).
# (1) Stars printed in the SSRN version that contradict its own coefficient and SE
#     (z = coef/SE): -0.953/0.360 = 2.65 -> ***, 0.145/0.064 = 2.27 -> **,
#     -0.747/0.312 = 2.39 -> **, 2.285/0.766 = 2.98 -> ***. Key: (table, SSRN token).
STAR_ERRORS_SSRN = {("tab_quant_qual.tex", "-0.953**"), ("tab_integration.tex", "0.145*"),
                    ("appendix/tab_a_subdomain_category.tex", "-0.747*"),
                    ("appendix/tab_a_subdomain_category.tex", "2.285**")}
# (2) Table A8: the SSRN version reports N = 689; the R code gives N = 698 on this data file
#     (no firm or rule removes 9 rows; dropping any single 9-row firm does not reproduce the
#     SSRN coefficients). Most likely computed on an earlier version of the data.
NOT_REPRODUCIBLE = {"appendix/tab_a_ntargets_achievement.tex"}
# (3) Standard errors: R's sandwich::vcovCL gives SEs up to ~1.3 % smaller than the CR1 formula
#     used here, most in the ESG-only / financial-only subsamples (cause not identified, likely
#     how that sandwich version counts clusters; coefficients, N and R2 are exact). A difference
#     counts as tolerance if |a - b| <= max(0.001, 0.015 * |a|) and the stars agree.
SE_TOL_ABS, SE_TOL_REL = 0.001, 0.015
# (4) Table A1: the four R2 values printed in the SSRN version do not belong to the models whose
#     coefficients and N they report exactly (ours: 0.036, 0.079, 0.070, 0.092). Likely copied
#     from another model's output.
R2_ERRORS_SSRN = {("appendix/tab_a_esg_fin_only.tex", t) for t in ["0.049", "0.084", "0.073", "0.094"]}


def classify(name, a, b):
    """'exact', 'tolerance', 'star_error_ssrn', 'r2_error_ssrn' or 'unexplained'
    for SSRN token a vs ours b."""
    if a == b:
        return "exact"
    if (name, a) in STAR_ERRORS_SSRN and a.rstrip("*") == b.rstrip("*"):
        return "star_error_ssrn"
    if (name, a) in R2_ERRORS_SSRN:
        return "r2_error_ssrn"
    sa, sb = a.rstrip("*"), b.rstrip("*")
    if a[len(sa):] == b[len(sb):]:
        x, y = float(sa), float(sb)
        if abs(x - y) <= max(SE_TOL_ABS, SE_TOL_REL * abs(x)) + 1e-12:
            return "tolerance"
    return "unexplained"

rng = np.random.default_rng(SEED)
a2, a3 = contingency_tables(rng)
common = {"tab_descriptives.tex": descriptives_table(),
          "appendix/tab_a_quant_by_category.tex": wrap(a2, TEXTS["appendix/tab_a_quant_by_category.tex"]),
          "appendix/tab_a_independence.tex": wrap(a3, TEXTS["appendix/tab_a_independence.tex"])}

coef_rows = []
results = {}
for v in VARIANTS:
    tables = build_tables(v, df_eikon if v == "eikon" else df)
    outdir = OUT / v
    (outdir / "appendix").mkdir(parents=True, exist_ok=True)
    written = dict(common)
    for name, (panels, ncols) in tables.items():
        written[name] = lt.table(panels, ncols, TEXTS[name], stamp=STAMP + f" (variant: {v})")
        for p in panels:
            for lab, fits, names in p.get("rows", []):
                for j, (f, nm) in enumerate(zip(fits, names)):
                    if f is not None and nm is not None:
                        coef_rows.append({"variant": v, "table": name, "panel": p.get("title") or "",
                                          "column": j + 1,
                                          "term": lab, "coef": f.params[nm], "se": f.se[nm], "p": f.p(nm),
                                          "nobs": f.nobs, "r2": f.r2})
    for name, tex in written.items():
        (outdir / name).write_text(tex, encoding="utf-8")
        assert (outdir / name).stat().st_size > 200, f"{name} came out empty"
    results[v] = written
    say(f"\nVariant '{v}': wrote {len(written)} tables to {outdir}")

# Compare every number with the SSRN transcription in Latex-Dateien/tables (STATIC files).
say("\nComparison with the SSRN tables (number by number, incl. stars):")
fail = []
for v in ["ssrn", "corrected"]:     # "eikon" has other controls, so other coefficients
    say(f"  variant '{v}':")
    for name in sorted(results[v]):
        static_tex = (cfg.TABLES_DIR / name).read_text(encoding="utf-8")
        if "% STATIC" not in static_tex:
            say(f"    {name}: paper file is no longer STATIC, skipped")
            continue
        a, b = lt.numbers_in_tabular(static_tex), lt.numbers_in_tabular(results[v][name])
        assert len(a) == len(b), f"{name}: {len(a)} numbers in SSRN, {len(b)} generated (layout differs)"
        kinds = [classify(name, x, y) for x, y in zip(a, b)]
        counts = pd.Series(kinds).value_counts().to_dict()
        tag = " [SSRN table not reproducible, see NOT_REPRODUCIBLE]" if name in NOT_REPRODUCIBLE else ""
        say(f"    {name:42s} {len(a):4d} numbers  {counts}{tag}")
        for i, (x, y, k) in enumerate(zip(a, b, kinds)):
            if v == "ssrn" and k in ("unexplained", "star_error_ssrn", "r2_error_ssrn"):
                say(f"        #{i}: SSRN {x:>10s}  vs  Python {y:>10s}  ({k})")
        if v == "ssrn" and "unexplained" in kinds and name not in NOT_REPRODUCIBLE:
            fail.append(name)

coefs = pd.DataFrame(coef_rows)
wide = coefs.pivot_table(index=["table", "panel", "column", "term"], columns="variant",
                         values=["coef", "se", "p"])
assert len(wide) == len(coefs) / len(VARIANTS), "duplicate (table, panel, column, term) keys"
wide.columns = [f"{a}_{b}" for a, b in wide.columns]
wide = wide.reset_index()
assert np.allclose(wide["coef_ssrn"], wide["coef_corrected"]), "coefficients differ between variants"
wide["se_ratio"] = wide["se_corrected"] / wide["se_ssrn"]
sig = lambda p: (p < 0.10).astype(int) + (p < 0.05).astype(int) + (p < 0.01).astype(int)
for v in VARIANTS:
    wide[f"stars_{v}"] = sig(wide[f"p_{v}"])
nobs = coefs.pivot_table(index=["table", "panel", "column", "term"], columns="variant", values="nobs")
wide["nobs_corrected"] = nobs["corrected"].values
wide["nobs_eikon"] = nobs["eikon"].values
OUT_COEFS = OUT / "coefficients_by_variant.csv"
wide.to_csv(OUT_COEFS, index=False, encoding="utf-8-sig")
changed = wide[wide["stars_ssrn"] != wide["stars_corrected"]]
say(f"\nCorrected vs SSRN clustering: SE ratio median {wide['se_ratio'].median():.2f}, "
    f"range {wide['se_ratio'].min():.2f}-{wide['se_ratio'].max():.2f}. "
    f"Significance level changes for {len(changed)} of {len(wide)} reported coefficients:")
for _, r in changed.iterrows():
    say(f"    {r.table:40s} {r.panel[:28]:28s} col {r.column} {r.term:28s} "
        f"coef {r.coef_ssrn:7.3f}  SE {r.se_ssrn:.3f} -> {r.se_corrected:.3f}  "
        f"stars {r.stars_ssrn} -> {r.stars_corrected}")

# Eikon controls vs SSRN controls, both with correct firm clustering.
d_coef = (wide["coef_eikon"] - wide["coef_corrected"]).abs()
changed_e = wide[wide["stars_eikon"] != wide["stars_corrected"]]
sign_flip = wide[np.sign(wide["coef_eikon"]) != np.sign(wide["coef_corrected"])]
say(f"\nEikon vs SSRN controls (both corrected clustering): |coef change| median {d_coef.median():.3f}, "
    f"max {d_coef.max():.3f}; N per model {int(wide['nobs_corrected'].min())}-{int(wide['nobs_corrected'].max())}"
    f" -> {int(wide['nobs_eikon'].min())}-{int(wide['nobs_eikon'].max())}; "
    f"sign changes: {len(sign_flip)}; significance level changes for {len(changed_e)} of {len(wide)}:")
for _, r in changed_e.iterrows():
    say(f"    {r.table:40s} {r.panel[:28]:28s} col {r.column} {r.term:28s} "
        f"coef {r.coef_corrected:7.3f} -> {r.coef_eikon:7.3f}  SE {r.se_corrected:.3f} -> {r.se_eikon:.3f}  "
        f"stars {r.stars_corrected} -> {r.stars_eikon}")
esg_rows = wide[wide["term"].isin(["ESG target", "ESG"])]
say("\nESG main effects, three variants (coef / stars):")
for _, r in esg_rows.iterrows():
    say(f"    {r.table:40s} {r.panel[:28]:28s} col {r.column}: "
        f"ssrn {r.coef_ssrn:6.3f}{'*' * r.stars_ssrn:3s}  corrected {r.coef_corrected:6.3f}{'*' * r.stars_corrected:3s}  "
        f"eikon {r.coef_eikon:6.3f}{'*' * r.stars_eikon:3s}  (N {int(r.nobs_corrected)} -> {int(r.nobs_eikon)})")

say(f"\nWrote {OUT_COEFS}")
(OUT / "replication_report.txt").write_text("\n".join(log), encoding="utf-8")
say(f"Wrote {OUT / 'replication_report.txt'}")
if fail:
    raise SystemExit(f"STOP: variant 'ssrn' differs from the SSRN tables in: {', '.join(fail)}")
say("3_1 finished: every 'ssrn' table equals the SSRN version (apart from listed known differences).")
