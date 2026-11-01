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
