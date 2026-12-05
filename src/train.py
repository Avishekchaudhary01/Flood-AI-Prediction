"""Train baseline models on the included DEMO dataset.
Replace dataset/raw/demo_flood_data.csv with verified, documented observations before research claims.
The demo labels are synthetic and are only for checking that the app runs end-to-end.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dataset" / "raw" / "demo_flood_data.csv"
MODEL_DIR = ROOT / "models"
FEATURES = ["rainfall_24h", "rainfall_72h", "river_discharge", "soil_wetness", "elevation", "temperature_c"]

def main():
    df = pd.read_csv(DATA)
    X, y = df[FEATURES], df["flood_risk"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("classifier", RandomForestClassifier(n_estimators=250, max_depth=8,
                                              class_weight="balanced", random_state=42))
    ])
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print("Demo holdout accuracy:", round(accuracy_score(y_test, pred), 3))
    print(classification_report(y_test, pred, zero_division=0))
    print("Confusion matrix:\n", confusion_matrix(y_test, pred))
    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_DIR / "flood_model.joblib")
    print("Saved:", MODEL_DIR / "flood_model.joblib")
    print("WARNING: Metrics from synthetic demo data are not evidence of real-world flood prediction.")

if __name__ == "__main__":
    main()
