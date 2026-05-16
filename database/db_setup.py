import sqlite3
from pathlib import Path

DB_PATH = "/home/iot-client-1/Projet-Reseau/database/iot_telemetry.db"

Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA journal_mode=WAL;")
conn.execute("PRAGMA foreign_keys=OFF;")

conn.executescript("""
CREATE TABLE IF NOT EXISTS telemetry (
    sensor_id TEXT PRIMARY KEY,
    sensor_type TEXT CHECK(sensor_type IN ('temperature','humidity','pressure')) NOT NULL,
    value REAL NOT NULL,
    battery INTEGER NOT NULL,
    status TEXT DEFAULT 'ok',
    timestamp TEXT NOT NULL,
    inserted_at TEXT DEFAULT (datetime('now','utc'))
);
""")

conn.commit()
conn.close()
print("Database created with WAL mode")
