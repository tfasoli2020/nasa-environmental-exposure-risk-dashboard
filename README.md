# NASA Environmental Exposure Risk Dashboard
### Wildfire Smoke and Air Quality Case Study — 2021 Dixie Fire, Northern California

> Built as a portfolio project focused on NASA Earth observation, environmental exposure analysis, and decision-support workflows.

---

## Summary

This project combines NASA FIRMS active fire detections with EPA ground-based PM2.5 air-quality observations to build a lightweight, reproducible environmental exposure risk workflow. Using the 2021 Dixie Fire as a case study, the analysis identifies periods and locations of elevated concurrent wildfire activity and air-quality degradation, and synthesises both signals into a transparent, illustrative risk index.

The workflow is fully local, requires no paid APIs or cloud services, and is designed to demonstrate how public Earth observation and environmental datasets can support situational awareness and decision-support applications.

---

## Research Question

> How can public wildfire activity and air-quality observations be combined into a lightweight decision-support workflow for identifying periods and locations of elevated environmental exposure risk during a major wildfire event?

**Sub-questions:**
1. When did wildfire activity peak during the case-study period?
2. How did PM2.5 observations change relative to the fire timeline?
3. Which monitoring stations showed the highest observed air-quality burden?
4. Can a transparent, composite risk score combine both signals into a single situational indicator?
5. What are the limitations of this type of dashboard for real decision-making?

---

## Why This Is Earth Observation Relevant

- **NASA FIRMS** (Fire Information for Resource Management System) provides near-real-time and archived active fire detections from VIIRS S-NPP and MODIS, and is a core NASA applied science product used by federal, state, and international emergency management agencies.
- Bridging satellite fire detection data with surface-level air-quality observations is a foundational workflow in environmental exposure research and wildfire smoke impact assessment.
- The project demonstrates how open Earth observation data can be integrated into reproducible Python pipelines for decision-support contexts — relevant to applied remote sensing, GIS, and environmental data science.

---

## Data Sources

| Dataset | Provider | Format | Date Range | Access |
|---------|----------|--------|------------|--------|
| VIIRS S-NPP Active Fire Detections (375m) | NASA FIRMS | CSV | Jul–Oct 2021 | Free, manual download |
| Daily PM2.5 Summary (Parameter 88101) | EPA AQS | CSV | 2021 | Free, manual download |

See [`data/README.md`](data/README.md) for step-by-step download instructions.

No API keys are required for either data source.

---

## Tools and Technologies

| Category | Library / Tool |
|----------|---------------|
| Data loading & processing | `pandas`, `numpy` |
| Visualisation | `matplotlib`, `seaborn` |
| Interactive mapping | `folium` |
| Notebook environment | `jupyter` |
| Language | Python 3.9+ |

---

## Methodology

```
1. Download raw data (FIRMS CSV + EPA PM2.5 CSV) → data/raw/
         │
         ▼
2. Load & validate raw files
   fire_loader.py  ──→  spatial + temporal filter (Northern CA, Jul–Oct 2021)
   air_quality_loader.py ──→ state/county filter + column normalisation
         │
         ▼
3. Aggregate to daily metrics
   Fire:  daily detection count, mean FRP, max FRP
   AQ:    daily mean PM2.5, max PM2.5, station count
   AQ:    station-level mean/max PM2.5 summary
         │
         ▼
4. Merge on date over full study window (Jul 1 – Oct 31, 2021)
   preprocessing.py ──→ left join over complete date range
         │
         ▼
5. Compute illustrative risk index
   risk_index = 0.4×PM2.5_norm + 0.3×fire_count_norm + 0.3×FRP_mean_norm
   (min-max scaled; missing values → 0)
         │
         ▼
6. Generate figures, interactive map, summary tables
   outputs/figures/   outputs/maps/   outputs/tables/
```

---

## Key Outputs

| Output | Description |
|--------|-------------|
| `outputs/figures/daily_fire_activity.png` | Daily FIRMS detection count and FRP trend |
| `outputs/figures/daily_pm25_trend.png` | Daily regional PM2.5 trend with EPA reference lines |
| `outputs/figures/fire_activity_vs_pm25.png` | Time series + scatter: fire activity vs. PM2.5 |
| `outputs/figures/exposure_risk_index.png` | Daily illustrative risk index with component breakdown |
| `outputs/figures/station_pm25_summary.png` | Top monitoring stations by mean PM2.5 |
| `outputs/maps/air_quality_station_map.html` | Interactive Folium map of monitoring stations |
| `outputs/tables/daily_environmental_risk.csv` | Date-level fire + AQ + risk index table |
| `outputs/tables/station_air_quality_summary.csv` | Station-level PM2.5 summary |

---

## Results Gallery

> Run the notebook to generate these figures. Once generated, they appear here.

**Daily Fire Activity (FIRMS VIIRS)**
![Daily Fire Activity](outputs/figures/daily_fire_activity.png)

**Daily PM2.5 Trend**
![Daily PM2.5 Trend](outputs/figures/daily_pm25_trend.png)

**Fire Activity vs. PM2.5**
![Fire Activity vs PM2.5](outputs/figures/fire_activity_vs_pm25.png)

**Illustrative Exposure Risk Index**
![Exposure Risk Index](outputs/figures/exposure_risk_index.png)

**Station PM2.5 Summary**
![Station PM2.5 Summary](outputs/figures/station_pm25_summary.png)

---

## How to Run Locally

**Requirements:** Python 3.9+

```bash
# 1. Clone the repository
git clone <repo-url>
cd nasa-environmental-exposure-risk-dashboard

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Download data (see data/README.md for instructions)
#    Place files at:
#      data/raw/firms_active_fire.csv
#      data/raw/air_quality.csv

# 5. Launch the notebook
jupyter notebook notebooks/NASA_Environmental_Exposure_Risk_Dashboard.ipynb
```

Run all cells from top to bottom. All outputs are written to `outputs/`.

---

## Data Download Instructions

See [`data/README.md`](data/README.md) for step-by-step instructions for both data sources. No billing information or API keys are required.

---

## Limitations

1. **Smoke transport lag** — Ground-level PM2.5 reflects local conditions after atmospheric transport. Same-day correlation with fire detections is imperfect and spatially variable.
2. **Sparse monitoring network** — EPA stations may not cover rural or elevated terrain where fire activity was concentrated during the Dixie Fire.
3. **Risk index is illustrative only** — Component weights (0.4 / 0.3 / 0.3) are not derived from epidemiological data. The index is a transparent demonstration tool and should not be used for health advisories or emergency management decisions.
4. **Single event, single region** — Results apply only to the 2021 Dixie Fire study window and Northern California bounding box. No generalization is implied.
5. **No atmospheric transport modeling** — This project does not use satellite-derived aerosol optical depth (AOD), HYSPLIT back-trajectories, or smoke dispersion models.
6. **Missing data imputation** — Days with no EPA observations are treated as 0 PM2.5, which is conservative but not necessarily accurate for actual data gaps.
7. **FIRMS confidence threshold** — All confidence levels (low, nominal, high) are included. High-confidence-only filtering would improve precision at the cost of completeness.

---

## Project Structure

```
nasa-environmental-exposure-risk-dashboard/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── LICENSE
├── notebooks/
│   └── NASA_Environmental_Exposure_Risk_Dashboard.ipynb
├── src/
│   ├── fire_loader.py
│   ├── air_quality_loader.py
│   ├── preprocessing.py
│   ├── risk_score.py
│   ├── visualization.py
│   └── analysis.py
├── data/
│   ├── README.md          ← download instructions
│   ├── raw/               ← not committed
│   └── processed/         ← not committed
├── outputs/
│   ├── figures/           ← committed PNGs
│   ├── maps/              ← committed HTML map
│   └── tables/            ← committed summary CSVs
└── docs/
    └── project_summary.md
```

---

## License

MIT — see [LICENSE](LICENSE).
