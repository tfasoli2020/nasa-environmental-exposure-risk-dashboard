# Project Summary — NASA Environmental Exposure Risk Dashboard

> This file is for personal reference: resume bullets, interview talking points, and skills documentation.
> It is NOT part of the public-facing README.

---

## Resume Bullet

**NASA Environmental Exposure Risk Dashboard** — Designed and built a reproducible Python pipeline integrating NASA FIRMS VIIRS satellite fire detections with EPA ground-based PM2.5 air-quality data to construct a transparent, date-level environmental exposure risk index for the 2021 Dixie Fire. Generated geospatial station maps (Folium), multi-panel trend figures (Matplotlib/Seaborn), and structured summary tables; documented methodology, data provenance, and limitations in a technical README.

---

## 60-Second Interview Explanation

My second project extends the FIRMS wildfire analysis I did for the Dixie Fire into a downstream question: after detecting active fire, what can we say about the environmental exposure risk for nearby communities?

I pulled EPA daily PM2.5 data for Northern California over the same July–October 2021 window, merged it with the daily FIRMS fire metrics I was already computing, and built a simple transparent risk index — basically a weighted sum of normalized fire count, fire radiative power, and PM2.5. I was careful to call it illustrative only, not a health model.

The outputs are five publication-quality figures, an interactive Folium station map, and two summary CSV tables — everything embedded directly in the README so someone can see results without running the code. The whole thing runs locally with `pip install -r requirements.txt` and two free CSV downloads.

---

## 2-Minute Interview Explanation

The project grew out of a gap I noticed in my Dixie Fire project: I was characterizing fire activity well, but the satellite data alone doesn't tell you much about downstream human exposure. Wildfire smoke and PM2.5 is one of the clearest documented pathways from fire to public health impact, and EPA has free daily ground-station data that I could align with the FIRMS timeline.

The technical workflow has four main stages. First, I load and clean both datasets — the FIRMS CSV gets spatially filtered to a Northern California bounding box and temporally filtered to July–October 2021; the EPA PM2.5 CSV gets filtered to relevant counties in that region. Second, I aggregate both to daily metrics: fire count, mean FRP, max FRP on the fire side; mean PM2.5, max PM2.5, station count on the air-quality side. Third, I merge on date over the full 123-day window using a left join so every day is represented even when one source has gaps. Fourth, I apply min-max normalization to each component and combine them into a weighted risk index.

I put real care into the limitations section. The index weights aren't derived from epidemiology — I chose them to be transparent and adjustable, not authoritative. The monitoring network doesn't cover the fire origin well. PM2.5 lags behind fire activity because of transport time. I state all of this clearly in both the notebook and the README.

From a portfolio standpoint, this demonstrates I can work with multiple heterogeneous public datasets, build a reproducible end-to-end pipeline, communicate clearly about what the analysis does and does not support, and produce clean visual outputs that translate technical results into something a non-technical decision-maker could read.

---

## Skills Demonstrated

| Skill | Where |
|-------|-------|
| Data loading and cleaning (`pandas`) | `fire_loader.py`, `air_quality_loader.py` |
| Temporal and spatial filtering | Both loaders + preprocessing |
| Multi-dataset join / time-series alignment | `preprocessing.py` |
| Min-max normalization and composite scoring | `risk_score.py` |
| Multi-panel figure generation (`matplotlib`) | `visualization.py` |
| Statistical annotation (EPA reference lines) | `visualization.py` |
| Interactive geospatial mapping (`folium`) | `visualization.py` – `build_station_map` |
| Jupyter notebook workflow | `notebooks/` |
| Modular Python project structure | `src/` |
| Technical documentation and limitations framing | `README.md`, `data/README.md`, notebook |
| Version control hygiene (`.gitignore`, no secrets) | `.gitignore`, `.env.example` |

---

## How It Complements the Existing FIRMS Dixie Fire Project

| Dimension | FIRMS Wildfire Analysis | This Project |
|-----------|------------------------|--------------|
| Primary dataset | NASA FIRMS VIIRS detections | FIRMS + EPA PM2.5 |
| Focus | Fire detection and characterization | Environmental exposure risk |
| Geospatial output | Fire detection heatmaps | Monitoring station map |
| Core question | Where and when was fire active? | What was the downstream air-quality impact? |
| New techniques | — | Multi-source joins, risk indexing, Folium mapping |
| Audience framing | Scientific analysis | Decision-support workflow |

Together the two projects tell a connected story: detecting wildfire activity from orbit → communicating potential downstream environmental impact. This is relevant to applied Earth observation workflows used by agencies like FEMA, USFS, state air quality management districts, and NASA's own applied science programs.

---

## Honest Limitations

- The risk index weights are arbitrary and not validated against health outcomes.
- EPA ground stations are sparse in mountainous terrain — many areas near the Dixie Fire have no nearby monitor.
- This is a retrospective analysis of a well-documented event; it cannot be directly generalized to real-time operational use without significant additional work.
- No atmospheric transport modeling (e.g., HYSPLIT) or satellite aerosol data (e.g., MODIS AOD) is incorporated.
- PM2.5 is the only pollutant considered; wildfire smoke also contains CO, NO₂, and VOCs.

---

## Possible Future Improvements

1. **Add MODIS AOD** — Incorporate Terra/Aqua MAIAC AOD as a smoke-column proxy to supplement ground stations.
2. **HYSPLIT back-trajectories** — Connect individual fire detections to downwind station locations.
3. **Confidence-filtered FIRMS** — Offer a toggle between all-confidence and high-confidence-only detection subsets.
4. **Streamlit dashboard** — Convert the static notebook output into an interactive web app.
5. **Multi-year comparison** — Run the same pipeline over 2020 (North Complex) and 2022 (Mosquito Fire) for comparative context.
6. **Health outcome proxy** — If county-level ED visit data is available publicly, attempt a correlation (with appropriate caveats).
7. **Real-time data feed** — Connect to FIRMS NRT and AirNow API for a live monitoring prototype.
