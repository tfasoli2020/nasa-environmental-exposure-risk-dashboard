"""Merge daily fire and air-quality tables and fill gaps in the date range."""

import pandas as pd

STUDY_START = "2021-07-01"
STUDY_END = "2021-10-31"


def build_complete_date_range() -> pd.DataFrame:
    dates = pd.date_range(STUDY_START, STUDY_END, freq="D")
    return pd.DataFrame({"date": dates})


def merge_daily(
    daily_fire: pd.DataFrame,
    daily_aq: pd.DataFrame,
) -> pd.DataFrame:
    """
    Left-join fire and AQ tables on date over the full study window.
    Missing days receive NaN so the risk scorer can handle them explicitly.
    """
    base = build_complete_date_range()

    merged = (
        base.merge(daily_fire, on="date", how="left")
        .merge(daily_aq, on="date", how="left")
    )
    return merged
