"""
Compute an illustrative Environmental Exposure Risk Index.

IMPORTANT: This index is a transparent, portfolio-scale demonstration tool.
It is NOT an official health-risk model, NOT validated against epidemiological
outcomes, and NOT suitable for public-health advisories or emergency management.
The weights and formula are illustrative only.
"""

import numpy as np
import pandas as pd


WEIGHTS = {
    "pm25_norm": 0.4,
    "fire_count_norm": 0.3,
    "frp_mean_norm": 0.3,
}


def _minmax(series: pd.Series) -> pd.Series:
    """Min-max scale a series to [0, 1]; returns 0 if range is zero."""
    lo, hi = series.min(), series.max()
    if hi == lo:
        return pd.Series(np.zeros(len(series)), index=series.index)
    return (series - lo) / (hi - lo)


def compute_risk_index(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add normalised component columns and the composite risk index to df.

    Input df must contain: date, fire_count, frp_mean, pm25_mean.
    Missing values are filled with 0 before normalisation (treated as
    no observed activity), which is conservative but transparent.
    """
    out = df.copy()

    for col in ["fire_count", "frp_mean", "pm25_mean"]:
        if col not in out.columns:
            out[col] = 0.0

    out["fire_count"] = out["fire_count"].fillna(0)
    out["frp_mean"] = out["frp_mean"].fillna(0)
    out["pm25_mean"] = out["pm25_mean"].fillna(0)

    out["fire_count_norm"] = _minmax(out["fire_count"])
    out["frp_mean_norm"] = _minmax(out["frp_mean"])
    out["pm25_norm"] = _minmax(out["pm25_mean"])

    out["risk_index"] = (
        WEIGHTS["pm25_norm"] * out["pm25_norm"]
        + WEIGHTS["fire_count_norm"] * out["fire_count_norm"]
        + WEIGHTS["frp_mean_norm"] * out["frp_mean_norm"]
    )

    return out
