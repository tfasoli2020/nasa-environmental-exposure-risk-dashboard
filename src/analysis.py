"""High-level analysis helpers: print summary statistics and return table paths."""

from pathlib import Path
import pandas as pd

TABLES_DIR = Path("outputs/tables")


def save_daily_risk_table(df: pd.DataFrame) -> Path:
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    cols = [
        "date", "fire_count", "frp_mean", "frp_max",
        "pm25_mean", "pm25_max",
        "fire_count_norm", "frp_mean_norm", "pm25_norm",
        "risk_index",
    ]
    out_cols = [c for c in cols if c in df.columns]
    path = TABLES_DIR / "daily_environmental_risk.csv"
    df[out_cols].round(4).to_csv(path, index=False)
    print(f"  Saved: outputs/tables/daily_environmental_risk.csv")
    return path


def save_station_summary_table(station_df: pd.DataFrame) -> Path:
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    path = TABLES_DIR / "station_air_quality_summary.csv"
    station_df.round(2).to_csv(path, index=False)
    print(f"  Saved: outputs/tables/station_air_quality_summary.csv")
    return path


def print_key_stats(daily_df: pd.DataFrame) -> None:
    """Print a brief console summary of peak conditions."""
    if daily_df.empty:
        print("No data to summarise.")
        return

    peak_fire_row = daily_df.loc[daily_df["fire_count"].fillna(0).idxmax()]
    peak_pm25_row = daily_df.loc[daily_df["pm25_mean"].fillna(0).idxmax()]
    peak_risk_row = daily_df.loc[daily_df["risk_index"].fillna(0).idxmax()]

    print("\n── Key Period Statistics ──────────────────────────────")
    print(f"  Study window      : 2021-07-01 to 2021-10-31")
    print(f"  Total fire detections : {int(daily_df['fire_count'].sum()):,}")
    print(f"  Peak fire day     : {peak_fire_row['date'].date()} "
          f"({int(peak_fire_row['fire_count'])} detections)")
    print(f"  Peak PM2.5 day    : {peak_pm25_row['date'].date()} "
          f"({peak_pm25_row['pm25_mean']:.1f} µg/m³ mean)")
    print(f"  Peak risk index   : {peak_risk_row['date'].date()} "
          f"(score {peak_risk_row['risk_index']:.3f})")
    print("───────────────────────────────────────────────────────\n")
