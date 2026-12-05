<<<<<<< HEAD
# NepalFloodAI

An educational research prototype for classifying flood-risk categories in Nepal from environmental input features.

## Important safety and data note
The included `demo_flood_data.csv` is generated synthetic teaching data. The resulting model only verifies that the application pipeline works. Its predictions and metrics are **not valid for real flood forecasting** and must not be used for emergency decisions. Before making research claims, replace it with verified, documented observations and defensible labels from appropriate hydrological sources. Follow official Nepal DHM advisories.

## Features
- Random Forest baseline classifier (Low / Medium / High)
- Temperature input to represent an additional environmental influence related to Himalayan snow/glacier melt
- Temperature is saved in prediction history
- Flask web interface
- Prediction API (`POST /api/predict`)
- SQLite prediction history
- Dashboard and prediction form

## Setup (Windows)
```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/generate_demo_data.py
python src/train.py
python app.py
```
Open http://127.0.0.1:5000

## API example
`POST /api/predict` with JSON:
```json
{
  "location": "Koshi Basin",
  "rainfall_24h": 80,
  "rainfall_72h": 190,
  "river_discharge": 500,
  "soil_wetness": 0.75,
  "elevation": 300,
  "temperature_c": 24
}
```

## Feature definitions
- `rainfall_24h`: accumulated rainfall over preceding 24 hours, mm
- `rainfall_72h`: accumulated rainfall over preceding 72 hours, mm
- `river_discharge`: river discharge, m³/s
- `soil_wetness`: normalized index from 0 to 1 (document its source and definition)
- `elevation`: metres above mean sea level
- `temperature_c`: air temperature in degrees Celsius. It is an indirect contextual indicator: higher temperatures can accelerate seasonal snow/ice melt, which may add water to rivers. It is not a direct measurement of glacier melt; use measured/validated melt or snow data for stronger scientific claims.

Use identical definitions, units, and temporal alignment in training and inference. Temperature should be linked to the same station/location and time window as the other inputs. The included temperature and risk labels are synthetic demo values only, not measured observations.

## Real-data roadmap
1. Identify specific DHM stations / basin and time period.
2. Obtain licensed/available observed rainfall, discharge and flood-event records.
3. Align timestamps and station identifiers; handle missingness transparently.
4. Define target labels using documented observed events or official station thresholds.
5. Split by time (and preferably test on held-out stations/regions) to prevent leakage.
6. Compare baseline and tree models; report per-class precision, recall, F1 and confusion matrix.
7. Calibrate probabilities and independently validate before any operational interpretation.

## Suggested data sources
- Nepal Department of Hydrology and Meteorology: https://hydrology.gov.np/
- Copernicus GloFAS historical: https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical
- NASA GPM IMERG: https://gpm.nasa.gov/data/imerg

## Project limitations
This starter does not include live official data ingestion, a validated warning threshold, SMS gateway integration, GIS boundary datasets or a safety-certified alert system.
=======
# Flood-AI-Prediction
>>>>>>> f39ff30bfb8647f5b75bbb813b18d3a6424925b3
