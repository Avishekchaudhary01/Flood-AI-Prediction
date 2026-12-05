"""Small command-line prediction helper."""
from pathlib import Path
import joblib, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
model = joblib.load(ROOT / "models" / "flood_model.joblib")
sample = pd.DataFrame([{
    "rainfall_24h": 80, "rainfall_72h": 190, "river_discharge": 500,
    "soil_wetness": 0.75, "elevation": 300, "temperature_c": 24
}])
prediction = int(model.predict(sample)[0])
print({0: "Low", 1: "Medium", 2: "High"}.get(prediction, "Unknown"))
