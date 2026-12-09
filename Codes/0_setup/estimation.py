"""
estimation.py: model fitting with firm-clustered standard errors, shared by all analysis scripts.

Why our own sandwich instead of statsmodels' cov_type="cluster": we need full control over the
cluster vector, because the SSRN R code assigned clusters by row POSITION (see `r_cluster_ids`)
and the replication must be able to reproduce that as well as the correct assignment.

Variance: CR1 / sandwich::vcovCL(type = "HC1"), i.e.
    V = G/(G-1) * (N-1)/(N-K) * B^-1 (sum_g s_g s_g') B^-1
with B the Hessian (X'X for OLS, X'WX for Logit/Poisson) and s_g the summed scores of cluster g.
This equals R's vcovCL(type = "HC1", cadjust = TRUE).
"""
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats


@dataclass
class Fit:
    """One estimated model: coefficients, clustered SEs, fit statistic, the rows used."""
    kind: str                     # "logit", "ols", "poisson"
    params: pd.Series
    se: pd.Series
    nobs: int
    r2: float                     # McFadden pseudo-R2 (logit), adj. R2 (ols), nan (poisson)
    rows: np.ndarray              # positions (0-based) of the used rows in the estimation frame
    model: object = field(repr=False)
    vcov: np.ndarray = field(repr=False)

    def p(self, name):
        z = self.params[name] / self.se[name]
        # R's coeftest uses t(df_resid) for lm and z (normal) for glm
        if self.kind == "ols":
            return 2 * stats.t.sf(abs(z), self.model.df_resid)
        return 2 * stats.norm.sf(abs(z))


def _cluster_vcov(bread_inv, scores, groups, n, k):
    codes = pd.factorize(pd.Series(groups), sort=True)[0]
    if (codes < 0).any():
        raise ValueError("missing cluster id in the estimation sample")
    G = codes.max() + 1
    S = np.zeros((G, scores.shape[1]))
    np.add.at(S, codes, scores)
    meat = S.T @ S
    adj = G / (G - 1) * (n - 1) / (n - k)
    return adj * bread_inv @ meat @ bread_inv


def fit(kind, formula, data, cluster_of_rows):
    """Fit `formula` on `data` and cluster the SEs.

    cluster_of_rows: function(rows) -> cluster ids, given the 0-based positions (in `data`,
    after its index is reset) of the rows the model actually used. Pass
    `correct_clusters(data, "company")` for the right assignment.
    """
    data = data.reset_index(drop=True)
    if kind == "ols":
        m = smf.ols(formula, data).fit()
    elif kind == "logit":
        m = smf.glm(formula, data, family=sm.families.Binomial()).fit()
    elif kind == "poisson":
        m = smf.glm(formula, data, family=sm.families.Poisson()).fit()
    else:
        raise ValueError(kind)

    rows = np.asarray(m.model.data.row_labels, dtype=int)
    X = m.model.exog
    y = m.model.endog
    n, k = X.shape
    if kind == "ols":
        bread = X.T @ X
        scores = X * m.resid.values[:, None]
    else:
        mu = m.fittedvalues.values
        w = mu * (1 - mu) if kind == "logit" else mu
        bread = X.T @ (X * w[:, None])
        scores = X * (y - mu)[:, None]
    V = _cluster_vcov(np.linalg.inv(bread), scores, cluster_of_rows(rows), n, k)
    se = pd.Series(np.sqrt(np.diag(V)), index=m.params.index)

    if kind == "logit":
        ll_null = sm.GLM(y, np.ones((n, 1)), family=sm.families.Binomial()).fit().llf
        r2 = 1 - m.llf / ll_null
    elif kind == "ols":
        r2 = m.rsquared_adj
    else:
        r2 = float("nan")
    return Fit(kind, m.params, se, n, r2, rows, m, V)


def correct_clusters(data, firm_var):
    """Cluster id of each used row = the firm of that row."""
    firms = data.reset_index(drop=True)[firm_var].to_numpy()
    return lambda rows: firms[rows]


def r_cluster_ids(full_data, firm_var):
    """Same lookup as `correct_clusters`, but into the data the R helper was GIVEN (often the
    unfiltered data), not the estimation data. Reproduces the cluster assignment of the SSRN R code (02_helpers.R, vcovCL_firm_HC1).

    That helper took the row names of model.frame(mod) as positions into `data_full`. After
    dplyr::filter() the row names restart at 1, so whenever the model was estimated on a
    filtered subset, row i of the model got the firm of row i of the UNFILTERED data. Used only
    to show that the SSRN numbers are reproduced; all new results use `correct_clusters`.
    """
    firms = full_data.reset_index(drop=True)[firm_var].to_numpy()
    return lambda rows: firms[rows]


def stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else ""


def emmeans_response(fit, data, cells, average_over, numeric_vars):
    """emmeans-style estimated marginal means on the response scale (Poisson/Logit).

    cells: {label: {column: value}} fixing the focal factor (e.g. the index dummies).
    Reference grid as R's emmeans: numeric covariates at their mean in the estimation sample,
    equal weights over the levels of the `average_over` factors. The average is taken on the
    link scale and then back-transformed.
    """
    used = data.reset_index(drop=True).iloc[fit.rows]
    grid_base = {v: used[v].mean() for v in numeric_vars}
    other_levels = [sorted(used[f].dropna().unique()) for f in average_over]
    out = {}
    for label, fixed in cells.items():
        rows = []
        for combo in pd.MultiIndex.from_product(other_levels):
            r = dict(grid_base)
            r.update(fixed)
            r.update(dict(zip(average_over, combo)))
            rows.append(r)
        eta = np.asarray(fit.model.predict(pd.DataFrame(rows), which="linear"))
        mean_eta = eta.mean()
        out[label] = float(np.exp(mean_eta)) if fit.kind == "poisson" else float(1 / (1 + np.exp(-mean_eta)))
    return out
