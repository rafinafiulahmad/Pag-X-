# backend/models/db.py
import os
import sqlite3
import bcrypt
import logging

logger = logging.getLogger(__name__)

# Try to import psycopg2 to enable PostgreSQL capabilities
try:
    import psycopg2
    import psycopg2.extras
    from psycopg2.extras import DictCursor
    HAS_POSTGRES = True
except ImportError:
    HAS_POSTGRES = False

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "pag_system.db")

# PostgreSQL custom connection wrappers
class SafePostgresCursor(DictCursor if HAS_POSTGRES else object):
    """
    Psycopg2 cursor subclass that translates SQLite-style '?' placeholders
    to PostgreSQL '%s' placeholders, ensuring 100% compatibility.
    """
    def execute(self, query, vars=None):
        if query and isinstance(query, str):
            query = query.replace('?', '%s')
        return super().execute(query, vars)

    def executemany(self, query, vars_list):
        if query and isinstance(query, str):
            query = query.replace('?', '%s')
        return super().executemany(query, vars_list)

class PostgresConnectionWrapper:
    """
    Wraps standard psycopg2 connections to provide exact sqlite3 compatibility
    (e.g., cursor method interceptor, custom row_factory support).
    """
    def __init__(self, conn):
        self._conn = conn

    def cursor(self):
        return self._conn.cursor(cursor_factory=SafePostgresCursor)

    def commit(self):
        return self._conn.commit()

    def rollback(self):
        return self._conn.rollback()

    def close(self):
        return self._conn.close()

    def execute(self, query, vars=None):
        cur = self.cursor()
        cur.execute(query, vars)
        return cur

    def executemany(self, query, vars_list):
        cur = self.cursor()
        cur.executemany(query, vars_list)
        return cur

def get_db_connection():
    """
    PAG-X Hybrid Database Router:
    Attempts to establish PostgreSQL database connection if configured,
    otherwise gracefully falls back to local SQLite engine.
    """
    if HAS_POSTGRES:
        pg_db = os.environ.get("POSTGRES_DB", "postgres")
        pg_user = os.environ.get("POSTGRES_USER", "postgres")
        pg_pw = os.environ.get("POSTGRES_PASSWORD", "postgres")
        pg_host = os.environ.get("POSTGRES_HOST", "localhost")
        pg_port = os.environ.get("POSTGRES_PORT", "5432")

        try:
            conn = psycopg2.connect(
                dbname=pg_db,
                user=pg_user,
                password=pg_pw,
                host=pg_host,
                port=pg_port,
                connect_timeout=3
            )
            return PostgresConnectionWrapper(conn)
        except Exception as e:
            pass

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """
    Bootstraps the target database, creating necessary schemas and default admin seeding.
    Handles differences between SQLite and PostgreSQL SQL dialects natively.
    """
    conn = get_db_connection()
    c = conn.cursor()

    is_postgres = not isinstance(conn, sqlite3.Connection)

    # 1. Users Schema
    if is_postgres:
        c.execute("""CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username VARCHAR(100) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            role VARCHAR(50) NOT NULL DEFAULT 'viewer',
            full_name VARCHAR(200),
            organization VARCHAR(200),
            last_login VARCHAR(100),
            created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        )""")
    else:
        c.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'viewer',
            full_name TEXT,
            organization TEXT,
            last_login TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

    # 2. Districts Master Table
    if is_postgres:
        c.execute("""CREATE TABLE IF NOT EXISTS districts (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) UNIQUE NOT NULL,
            bangla_name VARCHAR(100) NOT NULL,
            division VARCHAR(100) NOT NULL,
            lat DOUBLE PRECISION NOT NULL,
            lon DOUBLE PRECISION NOT NULL,
            population_2022 INTEGER NOT NULL,
            area_sq_km DOUBLE PRECISION NOT NULL,
            susceptible_hazards VARCHAR(255)[] NOT NULL,
            weather_city_id INTEGER,
            created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        )""")
    else:
        c.execute("""CREATE TABLE IF NOT EXISTS districts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            bangla_name TEXT NOT NULL,
            division TEXT NOT NULL,
            lat REAL NOT NULL,
            lon REAL NOT NULL,
            population_2022 INTEGER NOT NULL,
            area_sq_km REAL NOT NULL,
            susceptible_hazards TEXT NOT NULL,
            weather_city_id INTEGER,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

    # 3. Real-Time Weather Readings
    if is_postgres:
        c.execute("""CREATE TABLE IF NOT EXISTS weather_data (
            id SERIAL PRIMARY KEY,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            recorded_at TIMESTAMP WITH TIME ZONE NOT NULL,
            rainfall_mm DOUBLE PRECISION NOT NULL DEFAULT 0.0,
            temperature_c DOUBLE PRECISION NOT NULL,
            humidity_percent DOUBLE PRECISION NOT NULL,
            wind_speed_kmh DOUBLE PRECISION NOT NULL,
            surface_pressure_hpa DOUBLE PRECISION,
            cloud_cover_percent DOUBLE PRECISION,
            data_source VARCHAR(100) DEFAULT 'OpenWeatherMap',
            created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        )""")
    else:
        c.execute("""CREATE TABLE IF NOT EXISTS weather_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            recorded_at TEXT NOT NULL,
            rainfall_mm REAL NOT NULL DEFAULT 0.0,
            temperature_c REAL NOT NULL,
            humidity_percent REAL NOT NULL,
            wind_speed_kmh REAL NOT NULL,
            surface_pressure_hpa REAL,
            cloud_cover_percent REAL,
            data_source TEXT DEFAULT 'OpenWeatherMap',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

    # 4. River & Hydrology Ingestion Table
    if is_postgres:
        c.execute("""CREATE TABLE IF NOT EXISTS river_data (
            id SERIAL PRIMARY KEY,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            station_name VARCHAR(150) NOT NULL,
            river_name VARCHAR(150) NOT NULL,
            recorded_at TIMESTAMP WITH TIME ZONE NOT NULL,
            water_level_m DOUBLE PRECISION NOT NULL,
            danger_level_m DOUBLE PRECISION NOT NULL,
            soil_moisture_percent DOUBLE PRECISION NOT NULL DEFAULT 50.0,
            data_source VARCHAR(100) DEFAULT 'BWDB FFWC',
            created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        )""")
    else:
        c.execute("""CREATE TABLE IF NOT EXISTS river_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            station_name TEXT NOT NULL,
            river_name TEXT NOT NULL,
            recorded_at TEXT NOT NULL,
            water_level_m REAL NOT NULL,
            danger_level_m REAL NOT NULL,
            soil_moisture_percent REAL NOT NULL DEFAULT 50.0,
            data_source TEXT DEFAULT 'BWDB FFWC',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

    # 5. Historical Disaster Log
    if is_postgres:
        c.execute("""CREATE TABLE IF NOT EXISTS disaster_history (
            id SERIAL PRIMARY KEY,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            disaster_type VARCHAR(100) NOT NULL,
            year INTEGER NOT NULL,
            month INTEGER,
            lives_affected INTEGER DEFAULT 0,
            economic_loss_crore DOUBLE PRECISION DEFAULT 0.0,
            severity_index DOUBLE PRECISION NOT NULL CHECK (severity_index BETWEEN 0.0 AND 10.0),
            data_source VARCHAR(100) DEFAULT 'EM-DAT',
            created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        )""")
    else:
        c.execute("""CREATE TABLE IF NOT EXISTS disaster_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            disaster_type TEXT NOT NULL,
            year INTEGER NOT NULL,
            month INTEGER,
            lives_affected INTEGER DEFAULT 0,
            economic_loss_crore REAL DEFAULT 0.0,
            severity_index REAL NOT NULL,
            data_source TEXT DEFAULT 'EM-DAT',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

    # 6. Population & Vulnerable Demographics
    if is_postgres:
        c.execute("""CREATE TABLE IF NOT EXISTS population_data (
            id SERIAL PRIMARY KEY,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            year INTEGER NOT NULL,
            density_per_sq_km DOUBLE PRECISION NOT NULL,
            vulnerable_children_percent DOUBLE PRECISION NOT NULL,
            vulnerable_elderly_percent DOUBLE PRECISION NOT NULL,
            extreme_poverty_headcount_percent DOUBLE PRECISION NOT NULL,
            data_source VARCHAR(100) DEFAULT 'BBS Census & WorldPop',
            created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(district_id, year)
        )""")
    else:
        c.execute("""CREATE TABLE IF NOT EXISTS population_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            year INTEGER NOT NULL,
            density_per_sq_km REAL NOT NULL,
            vulnerable_children_percent REAL NOT NULL,
            vulnerable_elderly_percent REAL NOT NULL,
            extreme_poverty_headcount_percent REAL NOT NULL,
            data_source TEXT DEFAULT 'BBS Census & WorldPop',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(district_id, year)
        )""")

    # 7. Infrastructure Exposure
    if is_postgres:
        c.execute("""CREATE TABLE IF NOT EXISTS infrastructure_data (
            id SERIAL PRIMARY KEY,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            amenity_type VARCHAR(100) NOT NULL,
            name VARCHAR(255) NOT NULL,
            lat DOUBLE PRECISION NOT NULL,
            lon DOUBLE PRECISION NOT NULL,
            capacity_people INTEGER DEFAULT 0,
            structural_material VARCHAR(150),
            osm_node_id BIGINT UNIQUE,
            created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        )""")
    else:
        c.execute("""CREATE TABLE IF NOT EXISTS infrastructure_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
            amenity_type TEXT NOT NULL,
            name TEXT NOT NULL,
            lat REAL NOT NULL,
            lon REAL NOT NULL,
            capacity_people INTEGER DEFAULT 0,
            structural_material TEXT,
            osm_node_id INTEGER UNIQUE,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

    # 8. Advanced Climate Assessments
    if is_postgres:
        c.execute("""CREATE TABLE IF NOT EXISTS risk_assessments (
            id SERIAL PRIMARY KEY,
            region VARCHAR(100) NOT NULL,
            primary_disaster VARCHAR(100) NOT NULL,
            overall_score DOUBLE PRECISION NOT NULL,
            risk_level VARCHAR(50) NOT NULL,
            rainfall_mm DOUBLE PRECISION DEFAULT 0.0,
            temperature_c DOUBLE PRECISION DEFAULT 0.0,
            wind_speed_kmh DOUBLE PRECISION DEFAULT 0.0,
            river_level_m DOUBLE PRECISION DEFAULT 0.0,
            soil_moisture DOUBLE PRECISION DEFAULT 0.0,
            historical_records DOUBLE PRECISION DEFAULT 0.0,
            flood_score DOUBLE PRECISION DEFAULT 0.0,
            cyclone_score DOUBLE PRECISION DEFAULT 0.0,
            drought_score DOUBLE PRECISION DEFAULT 0.0,
            heatwave_score DOUBLE PRECISION DEFAULT 0.0,
            erosion_score DOUBLE PRECISION DEFAULT 0.0,
            reasoning TEXT,
            future_impact_narrative TEXT,
            emergency_alert VARCHAR(150),
            bangla_citizen_advisory TEXT,
            ngo_action_plan TEXT,
            government_action_plan TEXT,
            situation_report TEXT,
            ai_image_prompt TEXT,
            ai_video_prompt TEXT,
            social_campaign TEXT,
            press_release TEXT,
            scenario_a_json TEXT,
            scenario_b_json TEXT,
            sdg_mapping_json TEXT,
            assessed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        )""")
    else:
        c.execute("""CREATE TABLE IF NOT EXISTS risk_assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            region TEXT NOT NULL,
            primary_disaster TEXT NOT NULL,
            overall_score REAL NOT NULL,
            risk_level TEXT NOT NULL,
            rainfall_mm REAL DEFAULT 0,
            temperature_c REAL DEFAULT 0,
            wind_speed_kmh REAL DEFAULT 0,
            river_level_m REAL DEFAULT 0,
            soil_moisture REAL DEFAULT 0,
            historical_records REAL DEFAULT 0,
            flood_score REAL DEFAULT 0,
            cyclone_score REAL DEFAULT 0,
            drought_score REAL DEFAULT 0,
            heatwave_score REAL DEFAULT 0,
            erosion_score REAL DEFAULT 0,
            reasoning TEXT,
            future_impact_narrative TEXT,
            emergency_alert TEXT,
            bangla_citizen_advisory TEXT,
            ngo_action_plan TEXT,
            government_action_plan TEXT,
            situation_report TEXT,
            ai_image_prompt TEXT,
            ai_video_prompt TEXT,
            social_campaign TEXT,
            press_release TEXT,
            scenario_a_json TEXT,
            scenario_b_json TEXT,
            sdg_mapping_json TEXT,
            assessed_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

    # 9. Alerts Log Schema
    if is_postgres:
        c.execute("""CREATE TABLE IF NOT EXISTS alerts_log (
            id SERIAL PRIMARY KEY,
            region VARCHAR(100) NOT NULL,
            disaster_type VARCHAR(100) NOT NULL,
            risk_level VARCHAR(50) NOT NULL,
            alert_text TEXT,
            channel VARCHAR(50) DEFAULT 'dashboard',
            sent_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        )""")
    else:
        c.execute("""CREATE TABLE IF NOT EXISTS alerts_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            region TEXT NOT NULL,
            disaster_type TEXT NOT NULL,
            risk_level TEXT NOT NULL,
            alert_text TEXT,
            channel TEXT DEFAULT 'dashboard',
            sent_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

    # Seed default admin
    c.execute("SELECT id FROM users WHERE username = ?", ("admin",))
    if not c.fetchone():
        pw = bcrypt.hashpw(b"Admin@1234", bcrypt.gensalt()).decode()
        c.execute(
            "INSERT INTO users (username, password_hash, role, full_name, organization) VALUES (?,?,?,?,?)",
            ("admin", pw, "admin", "System Administrator", "PAG-X Climate Resilience Platform")
        )

    conn.commit()
    conn.close()
    
    db_type = "PostgreSQL" if is_postgres else "SQLite (Fallback)"
    print(f"✅ PAG-X hybrid database ready. Active engine: {db_type}")
