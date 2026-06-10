"""Generate all required output figures and the Folium station map."""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns
import pandas as pd
import numpy as np

FIGURES_DIR = Path("outputs/figures")
MAPS_DIR = Path("outputs/maps")

# Consistent style
plt.rcParams.update({
    "figure.dpi": 150,
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
})
PALETTE = sns.color_palette("flare", 8)


def _save(fig: plt.Figure, name: str) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES_DIR / name, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: outputs/figures/{name}")


# ── Figure 1 ──────────────────────────────────────────────────────────────────

def plot_daily_fire_activity(df: pd.DataFrame) -> None:
    """Daily fire detection count and mean FRP."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 6), sharex=True)

    ax1.bar(df["date"], df["fire_count"].fillna(0),
            color=PALETTE[6], width=1, label="Detection count")
    ax1.set_ylabel("Daily Detections")
    ax1.set_title("NASA FIRMS VIIRS — Daily Active Fire Detections\n"
                  "Northern California · July – October 2021", fontsize=12)
    ax1.legend(frameon=False)

    ax2.plot(df["date"], df["frp_mean"].fillna(0),
             color=PALETTE[4], lw=1.5, label="Mean FRP (MW)")
    ax2.fill_between(df["date"], df["frp_mean"].fillna(0), alpha=0.25,
                     color=PALETTE[4])
    ax2.set_ylabel("Fire Radiative Power (MW)")
    ax2.set_xlabel("Date")
    ax2.legend(frameon=False)

    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    ax2.xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
    fig.autofmt_xdate(rotation=30)

    fig.tight_layout()
    _save(fig, "daily_fire_activity.png")


# ── Figure 2 ──────────────────────────────────────────────────────────────────

def plot_daily_pm25_trend(df: pd.DataFrame) -> None:
    """Daily regional-mean PM2.5 trend."""
    fig, ax = plt.subplots(figsize=(12, 4))

    ax.plot(df["date"], df["pm25_mean"], color=PALETTE[2], lw=1.5,
            label="Regional mean PM2.5 (µg/m³)")
    ax.fill_between(df["date"], df["pm25_mean"], alpha=0.2, color=PALETTE[2])

    # EPA 24-hr NAAQS reference lines
    ax.axhline(35, color="orange", lw=1, ls="--", label="EPA 24-hr standard (35 µg/m³)")
    ax.axhline(55.4, color="red", lw=1, ls="--", label="Unhealthy threshold (55.4 µg/m³)")

    ax.set_ylabel("PM2.5 (µg/m³)")
    ax.set_xlabel("Date")
    ax.set_title("Daily Regional Mean PM2.5 — Northern California · 2021",
                 fontsize=12)
    ax.legend(frameon=False, fontsize=9)

    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
    fig.autofmt_xdate(rotation=30)

    fig.tight_layout()
    _save(fig, "daily_pm25_trend.png")


# ── Figure 3 ──────────────────────────────────────────────────────────────────

def plot_fire_vs_pm25(df: pd.DataFrame) -> None:
    """Dual-axis time series and scatter of fire count vs. PM2.5."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Time series
    ax = axes[0]
    color_fire = PALETTE[6]
    color_pm = PALETTE[2]
    ax2 = ax.twinx()

    ax.bar(df["date"], df["fire_count"].fillna(0) / 100,
           color=color_fire, alpha=0.6, width=1, label="Fire detections (scaled ÷100)")
    ax2.plot(df["date"], df["pm25_mean"], color=color_pm, lw=1.5,
             label="PM2.5 mean")

    ax.set_ylabel("Fire Detections (÷100)", color=color_fire)
    ax2.set_ylabel("PM2.5 (µg/m³)", color=color_pm)
    ax.set_title("Fire Activity and PM2.5 Over Time", fontsize=11)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    ax.xaxis.set_major_locator(mdates.MonthLocator())

    lines1, lab1 = ax.get_legend_handles_labels()
    lines2, lab2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, lab1 + lab2, frameon=False, fontsize=8)

    # Scatter — single colour, no colorbar
    ax3 = axes[1]
    valid = df.dropna(subset=["fire_count", "pm25_mean"])
    ax3.scatter(valid["fire_count"], valid["pm25_mean"],
                color=PALETTE[5], alpha=0.65, edgecolors="none", s=40)
    ax3.set_xlabel("Daily Fire Detections")
    ax3.set_ylabel("Daily Mean PM2.5 (µg/m³)")
    ax3.set_title("Fire Activity vs. PM2.5", fontsize=11)

    fig.suptitle("Wildfire Activity vs. PM2.5 — Northern California · 2021",
                 fontsize=13, y=1.01)
    fig.tight_layout()
    _save(fig, "fire_activity_vs_pm25.png")


# ── Figure 4 ──────────────────────────────────────────────────────────────────

def plot_exposure_risk_index(df: pd.DataFrame) -> None:
    """Daily illustrative risk index with component breakdown."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 6), sharex=True)

    ax1.plot(df["date"], df["risk_index"], color=PALETTE[7], lw=2,
             label="Composite Risk Index")
    ax1.fill_between(df["date"], df["risk_index"], alpha=0.3, color=PALETTE[7])
    ax1.set_ylabel("Risk Index (0–1)")
    ax1.set_title("Illustrative Environmental Exposure Risk Index\n"
                  "Northern California · July – October 2021\n"
                  "⚠ Not an official health model — for portfolio demonstration only",
                  fontsize=11)
    ax1.set_ylim(0, 1.05)
    ax1.legend(frameon=False)

    ax2.stackplot(
        df["date"],
        (0.4 * df["pm25_norm"].fillna(0)),
        (0.3 * df["fire_count_norm"].fillna(0)),
        (0.3 * df["frp_mean_norm"].fillna(0)),
        labels=["PM2.5 contribution (×0.4)", "Fire Count contribution (×0.3)", "FRP contribution (×0.3)"],
        colors=[PALETTE[2], PALETTE[5], PALETTE[7]],
        alpha=0.8,
    )
    ax2.set_ylim(0, 1.05)
    ax2.set_ylabel("Weighted Contribution to Risk Index")
    ax2.set_xlabel("Date")
    ax2.legend(loc="upper right", frameon=False, fontsize=8)

    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    ax2.xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
    fig.autofmt_xdate(rotation=30)

    fig.tight_layout()
    _save(fig, "exposure_risk_index.png")


# ── Figure 5 ──────────────────────────────────────────────────────────────────

def plot_station_pm25_summary(station_df: pd.DataFrame, top_n: int = 15) -> None:
    """Horizontal bar chart — top stations by mean PM2.5."""
    label_col = "site_name" if "site_name" in station_df.columns else station_df.columns[0]
    top = station_df.nlargest(top_n, "pm25_mean")

    fig, ax = plt.subplots(figsize=(10, max(4, top_n * 0.45)))
    bars = ax.barh(
        top[label_col].str[:35],
        top["pm25_mean"],
        color=PALETTE[5],
        edgecolor="none",
    )
    ax.bar_label(bars, fmt="%.1f", padding=3, fontsize=8)
    ax.set_xlabel("Mean PM2.5 (µg/m³)")
    ax.set_title(f"Top {top_n} Monitoring Stations by Mean PM2.5\n"
                 "Northern California · July – October 2021", fontsize=11)
    ax.invert_yaxis()

    fig.tight_layout()
    _save(fig, "station_pm25_summary.png")


# ── Folium map ─────────────────────────────────────────────────────────────────

def build_station_map(station_df: pd.DataFrame) -> None:
    """Interactive Folium map of monitoring stations coloured by mean PM2.5."""
    try:
        import folium
        from folium.plugins import MarkerCluster
    except ImportError:
        print("  folium not installed — skipping station map.")
        return

    if "latitude" not in station_df.columns or "longitude" not in station_df.columns:
        print("  No lat/lon in station data — skipping station map.")
        return

    MAPS_DIR.mkdir(parents=True, exist_ok=True)

    center_lat = station_df["latitude"].mean()
    center_lon = station_df["longitude"].mean()
    m = folium.Map(location=[center_lat, center_lon], zoom_start=7,
                   tiles="CartoDB positron")

    label_col = "site_name" if "site_name" in station_df.columns else "latitude"
    vmin = station_df["pm25_mean"].min()
    vmax = station_df["pm25_mean"].max()

    def _color(val: float) -> str:
        norm = (val - vmin) / max(vmax - vmin, 1e-6)
        r = int(255 * min(norm * 2, 1))
        g = int(255 * max(1 - norm * 2, 0))
        return f"#{r:02x}{g:02x}33"

    for _, row in station_df.dropna(subset=["latitude", "longitude"]).iterrows():
        popup_text = (
            f"<b>{row.get(label_col, 'Station')}</b><br>"
            f"Mean PM2.5: {row['pm25_mean']:.1f} µg/m³<br>"
            f"Max PM2.5: {row['pm25_max']:.1f} µg/m³<br>"
            f"Observation days: {int(row.get('observation_days', 0))}"
        )
        folium.CircleMarker(
            location=[row["latitude"], row["longitude"]],
            radius=8,
            color=_color(row["pm25_mean"]),
            fill=True,
            fill_opacity=0.75,
            popup=folium.Popup(popup_text, max_width=250),
        ).add_to(m)

    out_path = MAPS_DIR / "air_quality_station_map.html"
    m.save(str(out_path))
    print(f"  Saved: outputs/maps/air_quality_station_map.html")
