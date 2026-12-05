"""Basic preprocessing helper for a real CSV with the documented feature columns."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["rainfall_24h", "rainfall_72h", "river_discharge", "soil_wetness", "elevation"]
df = pd.read_csv(ROOT / "dataset" / "raw" / "demo_flood_data.csv")
df = df.drop_duplicates()
df[FEATURES] = df[FEATURES].apply(pd.to_numeric, errors="coerce")
df = df.dropna(subset=["flood_risk"])
out = ROOT / "dataset" / "processed"
out.mkdir(parents=True, exist_ok=True)
df.to_csv(out / "cleaned_data.csv", index=False)
print(f"Saved {len(df)} rows to {out / 'cleaned_data.csv'}")
