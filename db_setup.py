import sqlite3
import os

print("🔹 Running db_setup.py from:", os.getcwd())

try:
    # Connect to SQLite database
    conn = sqlite3.connect('air_quality.db')
    cursor = conn.cursor()
    print("🔹 Connected to database, creating tables...")

    # Create tables
    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS cities (
        city_id INTEGER PRIMARY KEY AUTOINCREMENT,
        city_name TEXT,
        country TEXT,
        latitude REAL,
        longitude REAL
    );

    CREATE TABLE IF NOT EXISTS air_quality (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        city_id INTEGER,
        timestamp TEXT,
        aqi INTEGER,
        pm25 REAL,
        pm10 REAL,
        no2 REAL,
        co REAL,
        so2 REAL,
        o3 REAL,
        FOREIGN KEY(city_id) REFERENCES cities(city_id)
    );

    CREATE TABLE IF NOT EXISTS weather (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        city_id INTEGER,
        timestamp TEXT,
        temperature REAL,
        humidity REAL,
        wind_speed REAL,
        FOREIGN KEY(city_id) REFERENCES cities(city_id)
    );
    """)

    conn.commit()
    conn.close()
    print("✅ Database setup complete! Tables created.")

except Exception as e:
    print("❌ Error:", e)
