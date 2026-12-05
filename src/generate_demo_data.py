"""Generate synthetic sample rows so the software can be tested end-to-end.
These are NOT Nepal observations and must never be used for scientific conclusions.
"""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(17)
n = 900
rain24 = rng.gamma(2.0, 28.0, n).clip(0, 300)
rain72 = (rain24 * rng.uniform(1.5, 3.2, n) + rng.normal(0, 25, n)).clip(0, 700)
discharge = (rain24 * rng.uniform(2.0, 5.0, n) + rng.normal(120, 100, n)).clip(10, 1800)
wet = rng.beta(3, 2, n).clip(0, 1)
elev = rng.uniform(50, 4500, n)
# Synthetic air-temperature values: generally cooler at higher elevations.
# These are demo values, not measured Nepal weather or glacier-melt observations.
temperature = (29.0 - 0.0055 * elev + rng.normal(0, 3.0, n)).clip(-12, 38)
score = (0.025*rain24 + 0.009*rain72 + 0.0015*discharge + 2.1*wet
         - 0.00035*elev + 0.045*temperature + rng.normal(0, 1.1, n))
risk = np.digitize(score, [5.2, 8.5]).astype(int)
df = pd.DataFrame({"rainfall_24h": rain24.round(2), "rainfall_72h": rain72.round(2),
                   "river_discharge": discharge.round(2), "soil_wetness": wet.round(3),
                   "elevation": elev.round(1), "temperature_c": temperature.round(1), "flood_risk": risk})
out = ROOT / "dataset" / "raw" / "demo_flood_data.csv"
out.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(out, index=False)
print(f"Generated {len(df)} synthetic demo rows: {out}")
print("WARNING: synthetic data only; not for real flood-risk use.")
