# Data Directory

Raw data files are **not committed to this repository**. Follow the instructions below to download and place the required files before running the notebook.

---

## Required Files

Place both files in `data/raw/` before running.

---

### 1. NASA FIRMS VIIRS S-NPP Active Fire Detections

**File name:** `data/raw/firms_active_fire.csv`

**Source:** [NASA FIRMS Archive Download](https://firms.modaps.eosdis.nasa.gov/download/)

**Steps:**

1. Go to [https://firms.modaps.eosdis.nasa.gov/download/](https://firms.modaps.eosdis.nasa.gov/download/)
2. Create a free NASA Earthdata account if you do not have one (no billing required).
3. Select **Archive Download**.
4. Choose:
   - **Source:** VIIRS S-NPP (375m)
   - **Region:** Draw a bounding box over Northern California (approx. 39–41°N, 120–122°W covers the Dixie Fire area)
   - **Date range:** 2021-07-01 to 2021-10-31
5. Download the CSV and rename it `firms_active_fire.csv`.
6. Place it in `data/raw/`.

**Expected columns include:** `latitude`, `longitude`, `bright_ti4`, `scan`, `track`, `acq_date`, `acq_time`, `satellite`, `confidence`, `frp`, `daynight`

---

### 2. EPA Air Quality — PM2.5 Daily Observations

**File name:** `data/raw/air_quality.csv`

**Source:** [EPA Air Quality System (AQS) Pre-Generated Data Files](https://aqs.epa.gov/aqsweb/airdata/download_files.html)

**Steps:**

1. Go to [https://aqs.epa.gov/aqsweb/airdata/download_files.html](https://aqs.epa.gov/aqsweb/airdata/download_files.html)
2. Under **Daily Summary Data**, find the row for **PM2.5 - Local Conditions** (`88101`).
3. Download the file for **2021** (e.g., `daily_88101_2021.zip`).
4. Extract the CSV from the zip archive.
5. Rename it `air_quality.csv` and place it in `data/raw/`.

> **Note:** The full national file is large (~200 MB). The preprocessing script filters it to Northern California automatically, so you only need to download once and the local cached copy stays in `data/raw/`.
> The full file is excluded from git via `.gitignore`.

**Expected columns include:** `Date Local`, `Arithmetic Mean`, `Local Site Name`, `County Name`, `State Name`, `Latitude`, `Longitude`, `CBSA Name` (these are the standard headers in EPA AQS daily summary files)

---

## What Gets Generated

After running the notebook, the following processed outputs are written to `outputs/`:

| File | Description |
|------|-------------|
| `outputs/figures/daily_fire_activity.png` | Daily FIRMS detection count and FRP trend |
| `outputs/figures/daily_pm25_trend.png` | Daily PM2.5 trend by station |
| `outputs/figures/fire_activity_vs_pm25.png` | Fire activity vs. PM2.5 relationship |
| `outputs/figures/exposure_risk_index.png` | Daily illustrative risk index |
| `outputs/figures/station_pm25_summary.png` | Top stations by PM2.5 burden |
| `outputs/maps/air_quality_station_map.html` | Folium interactive station map |
| `outputs/tables/daily_environmental_risk.csv` | Date-level joined risk table |
| `outputs/tables/station_air_quality_summary.csv` | Station-level summary |

---

## Notes

- `data/raw/` and `data/processed/` are excluded from version control via `.gitignore`.
- Only small summary CSV files in `outputs/tables/` are committed.
- No API keys or authentication tokens are required for either data source.
