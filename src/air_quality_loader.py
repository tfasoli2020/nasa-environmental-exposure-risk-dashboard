"""Load and validate EPA daily PM2.5 air-quality CSV."""

import pandas as pd
from pathlib import Path

AQ_PATH = Path("data/raw/air_quality.csv")

# Northern California state/county filter
TARGET_STATE = "California"
# Counties in or near the Dixie Fire smoke corridor
TARGET_COUNTIES = [
    "Plumas", "Butte", "Tehama", "Shasta", "Lassen",
    "Glenn", "Colusa", "Sutter", "Yuba", "Sacramento",
    "Yolo", "Solano", "Napa", "Sonoma",
]

STUDY_START = "2021-07-01"
STUDY_END = "2021-10-31"

PM25_COL_CANDIDATES = [
    "daily mean pm2.5 concentration",
    "arithmetic mean",
    "daily_mean_pm2.5_concentration",
]


def _find_pm25_col(columns: pd.Index) -> str:
    norm = {c.strip().lower(): c for c in columns}
    for candidate in PM25_COL_CANDIDATES:
        if candidate in norm:
            return norm[candidate]
    raise ValueError(
        f"Cannot find PM2.5 column. Columns present: {list(columns)}"
    )


def load_air_quality(path: Path = AQ_PATH) -> pd.DataFrame:
    """Return cleaned EPA PM2.5 observations filtered to the study region and window."""
    if not path.exists():
        raise FileNotFoundError(
            f"Air-quality CSV not found at '{path}'. "
            "See data/README.md for download instructions."
        )

    df = pd.read_csv(path, low_memory=False)

    # Normalise column names for matching, keep originals for data
    col_lower = {c.strip().lower(): c for c in df.columns}

    # Date — EPA AQS daily file uses "Date Local"; plain "Date" accepted as fallback
    date_col = col_lower.get("date local") or col_lower.get("date")
    if date_col is None:
        raise ValueError(
            "Expected a 'Date Local' or 'Date' column in the air-quality CSV. "
            f"Columns present: {list(df.columns)[:10]}"
        )
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
    df = df.dropna(subset=[date_col])
    df = df.rename(columns={date_col: "date"})

    # State filter
    state_col = col_lower.get("state name") or col_lower.get("state_name")
    if state_col:
        df = df[df[state_col].str.strip() == TARGET_STATE]

    # County filter
    county_col = col_lower.get("county name") or col_lower.get("county_name")
    if county_col:
        df = df[df[county_col].str.strip().isin(TARGET_COUNTIES)]

    # Temporal filter
    df = df[df["date"].between(STUDY_START, STUDY_END)]

    # Rename key columns to standard names
    pm25_orig = _find_pm25_col(df.columns)
    df = df.rename(columns={pm25_orig: "pm25"})

    # Latitude / longitude
    for src, tgt in [("latitude", "latitude"), ("longitude", "longitude")]:
        orig = col_lower.get(src)
        if orig:
            df = df.rename(columns={orig: tgt})

    # Site name — EPA AQS uses "Local Site Name"; plain "Site Name" accepted as fallback
    site_orig = (col_lower.get("local site name")
                 or col_lower.get("site name")
                 or col_lower.get("site_name"))
    if site_orig:
        df = df.rename(columns={site_orig: "site_name"})

    county_orig = col_lower.get("county name") or col_lower.get("county_name")
    if county_orig:
        df = df.rename(columns={county_orig: "county"})

    df["pm25"] = pd.to_numeric(df["pm25"], errors="coerce")
    df = df.dropna(subset=["pm25"])
    df = df.sort_values("date").reset_index(drop=True)
    return df


def aggregate_daily_aq(df: pd.DataFrame) -> pd.DataFrame:
    """Return daily PM2.5 metrics across all stations."""
    daily = (
        df.groupby("date")
        .agg(
            pm25_mean=("pm25", "mean"),
            pm25_max=("pm25", "max"),
            station_count=("pm25", "count"),
        )
        .reset_index()
    )
    return daily


def aggregate_station_aq(df: pd.DataFrame) -> pd.DataFrame:
    """Return per-station PM2.5 summary."""
    group_cols = ["site_name"] if "site_name" in df.columns else []
    if "county" in df.columns:
        group_cols.append("county")
    if "latitude" in df.columns:
        group_cols += ["latitude", "longitude"]

    if not group_cols:
        raise ValueError("No station identifier columns found.")

    agg = (
        df.groupby(group_cols)
        .agg(
            pm25_mean=("pm25", "mean"),
            pm25_max=("pm25", "max"),
            observation_days=("pm25", "count"),
        )
        .reset_index()
        .sort_values("pm25_mean", ascending=False)
    )
    return agg
