"""Load and validate NASA FIRMS VIIRS active fire detection CSV."""

import pandas as pd
from pathlib import Path

FIRMS_PATH = Path("data/raw/firms_active_fire.csv")

REQUIRED_COLS = {"acq_date", "latitude", "longitude", "frp"}

# Bounding box: Northern California (Dixie Fire region)
LAT_MIN, LAT_MAX = 38.0, 42.0
LON_MIN, LON_MAX = -123.0, -119.0

STUDY_START = "2021-07-01"
STUDY_END = "2021-10-31"


def load_firms(path: Path = FIRMS_PATH) -> pd.DataFrame:
    """Return cleaned FIRMS detections filtered to the study region and window."""
    if not path.exists():
        raise FileNotFoundError(
            f"FIRMS CSV not found at '{path}'. "
            "See data/README.md for download instructions."
        )

    df = pd.read_csv(path, low_memory=False)
    df.columns = df.columns.str.strip().str.lower()

    missing = REQUIRED_COLS - set(df.columns)
    if missing:
        raise ValueError(f"FIRMS CSV is missing expected columns: {missing}")

    df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")
    df = df.dropna(subset=["acq_date", "latitude", "longitude", "frp"])

    # Spatial filter
    df = df[
        (df["latitude"].between(LAT_MIN, LAT_MAX))
        & (df["longitude"].between(LON_MIN, LON_MAX))
    ]

    # Temporal filter
    df = df[df["acq_date"].between(STUDY_START, STUDY_END)]

    df = df.sort_values("acq_date").reset_index(drop=True)
    return df


def aggregate_daily_fire(df: pd.DataFrame) -> pd.DataFrame:
    """Return daily fire metrics: detection count, mean FRP, max FRP."""
    daily = (
        df.groupby("acq_date")
        .agg(
            fire_count=("frp", "count"),
            frp_mean=("frp", "mean"),
            frp_max=("frp", "max"),
        )
        .reset_index()
        .rename(columns={"acq_date": "date"})
    )
    return daily
