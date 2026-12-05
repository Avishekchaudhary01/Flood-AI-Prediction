import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent / "predictions.db"

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            location TEXT NOT NULL,
            rainfall_24h REAL, rainfall_72h REAL, river_discharge REAL,
            soil_wetness REAL, elevation REAL, temperature_c REAL, risk TEXT, confidence REAL
        )""")
        # Migrate databases created by earlier project versions.
        columns = {row[1] for row in conn.execute("PRAGMA table_info(predictions)")}
        if "temperature_c" not in columns:
            conn.execute("ALTER TABLE predictions ADD COLUMN temperature_c REAL")

def save_prediction(location, data, risk, confidence):
    with connect() as conn:
        conn.execute("""INSERT INTO predictions
        (location, rainfall_24h, rainfall_72h, river_discharge, soil_wetness, elevation, temperature_c, risk, confidence)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (location, data["rainfall_24h"], data["rainfall_72h"], data["river_discharge"],
         data["soil_wetness"], data["elevation"], data["temperature_c"], risk, confidence))

def get_predictions(limit=100):
    with connect() as conn:
        rows = conn.execute("SELECT * FROM predictions ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]
