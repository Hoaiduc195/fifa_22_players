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
