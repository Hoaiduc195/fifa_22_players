"""Utility functions for FIFA 22 data processing, visualization, and validation."""

import pandas as pd
import numpy as np


def check_data_shape(df: pd.DataFrame, step_name: str) -> None:
    """Print the current shape of the dataframe after a preprocessing step."""
    print(f"[{step_name}] Current Shape: {df.shape[0]:,} rows, {df.shape[1]:,} columns")


def missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Compute missing values count and percentage per column."""
    missing_count = df.isnull().sum()
    missing_pct = (missing_count / len(df)) * 100
    summary = pd.DataFrame({
        "Missing Count": missing_count,
        "Missing (%)": missing_pct.round(2)
    })
    return summary[summary["Missing Count"] > 0].sort_values(by="Missing Count", ascending=False)


def load_players(path) -> pd.DataFrame:
    """Read players_22.csv and fail with a clear message if the file is missing."""
    from pathlib import Path

    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Không tìm thấy CSV: {path}")
    return pd.read_csv(path, low_memory=False)


def primary_position(positions: pd.Series) -> pd.Series:
    return positions.str.split(",").str[0]


def parse_position_rating(series: pd.Series) -> pd.DataFrame:
    """Split position ratings such as '89+3' / '50-2' into base, modifier and total.
    """
    parts = series.astype("string").str.extract(r"^(\d+)([+-]\d+)?$")
    base = pd.to_numeric(parts[0])
    modifier = pd.to_numeric(parts[1]).fillna(0)
    modifier[base.isna()] = np.nan
    return pd.DataFrame({"base": base, "modifier": modifier, "total": base + modifier})


def flag_code(urls: pd.Series) -> pd.Series:
    """Country code from a SoFIFA flag URL, e.g. '.../flags/gb-eng.png' -> 'gb-eng'."""
    return urls.str.extract(r"flags/([^./]+)[.]png")[0]


def fit_hc3(data: pd.DataFrame, term: str, controls: str):
    """OLS `log_wage ~ term + controls` with HC3 robust standard errors."""
    import statsmodels.formula.api as smf  # imported here so notebooks without statsmodels can still use utils

    return smf.ols(f"log_wage ~ {term} + {controls}", data=data).fit(cov_type="HC3")


def tidy(res, prefix: str, label: str) -> pd.DataFrame:
    """Coefficients whose name starts with `prefix`, with 95% CI and wage gap % = exp(beta) - 1."""
    ci = res.conf_int()
    keep = [n for n in res.params.index if n.startswith(prefix)]
    t = pd.DataFrame({"coef": res.params[keep], "ci_low": ci.loc[keep, 0],
                      "ci_high": ci.loc[keep, 1], "p_value": res.pvalues[keep]})
    for c in ("coef", "ci_low", "ci_high"):
        t["pct_" + c.replace("coef", "diff")] = (np.exp(t[c]) - 1) * 100
    t["n_obs"] = int(res.nobs)
    t["spec"] = label
    return t.reset_index(names="term")


def forest(ax, table: pd.DataFrame, title: str, xlabel: str = "Chênh lệch lương điều chỉnh (%)") -> None:
    """Forest plot: point estimate and 95% CI for each row of `table` (needs pct_diff, pct_ci_low, pct_ci_high, label)."""
    y = np.arange(len(table))[::-1]
    ax.errorbar(table["pct_diff"], y,
                xerr=[table["pct_diff"] - table["pct_ci_low"], table["pct_ci_high"] - table["pct_diff"]],
                fmt="o", capsize=3)
    ax.axvline(0, color="grey", ls="--", lw=1)
    ax.set_yticks(y)
    ax.set_yticklabels(table["label"])
    ax.set_xlabel(xlabel)
    ax.set_title(title)


def outlier_summary(df: pd.DataFrame, columns, z_threshold: float = 3.0) -> pd.DataFrame:
    """Flag outlier *candidates* by the IQR (1.5x) rule and by |z| > z_threshold.

    Nothing is removed; the table only counts candidates and reports the fences.
    """
    rows = []
    for col in columns:
        s = df[col].dropna()
        q1, q3 = s.quantile([0.25, 0.75])
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        z = (s - s.mean()) / s.std(ddof=0)
        rows.append({
            "column": col, "n": len(s), "min": s.min(), "q1": q1, "median": s.median(),
            "q3": q3, "max": s.max(), "fence_low": low, "fence_high": high,
            "iqr_out": int(((s < low) | (s > high)).sum()),
            "iqr_low": int((s < low).sum()), "iqr_high": int((s > high).sum()),
            "iqr_out_%": round(((s < low) | (s > high)).mean() * 100, 2),
            "z_out": int((z.abs() > z_threshold).sum()), "skew": round(s.skew(), 2),
        })
    return pd.DataFrame(rows).set_index("column")
