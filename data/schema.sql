-- schema.sql
-- PAG-X PostgreSQL Real-Data Climate Resiliency Schema
-- Designed for enterprise-scale climate intelligence for Bangladesh

-- 1. Districts Master Table
CREATE TABLE IF NOT EXISTS districts (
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
);

-- 2. Real-Time Weather Readings
CREATE TABLE IF NOT EXISTS weather_data (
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
);

-- 3. River & Hydrology Ingestion Table
CREATE TABLE IF NOT EXISTS river_data (
    id SERIAL PRIMARY KEY,
    district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
    station_name VARCHAR(150) NOT NULL,
    river_name VARCHAR(150) NOT NULL,
    recorded_at TIMESTAMP WITH TIME ZONE NOT NULL,
    water_level_m DOUBLE PRECISION NOT NULL,
    danger_level_m DOUBLE PRECISION NOT NULL,
    soil_moisture_percent DOUBLE PRECISION NOT NULL DEFAULT 50.0,
    is_above_danger BOOLEAN GENERATED ALWAYS AS (water_level_m > danger_level_m) STORED,
    data_source VARCHAR(100) DEFAULT 'BWDB FFWC',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Historical Disaster Log (EM-DAT / CRED / ReliefWeb)
CREATE TABLE IF NOT EXISTS disaster_history (
    id SERIAL PRIMARY KEY,
    district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
    disaster_type VARCHAR(100) NOT NULL, -- Flood, Cyclone, Drought, etc.
    year INTEGER NOT NULL,
    month INTEGER,
    lives_affected INTEGER DEFAULT 0,
    economic_loss_crore DOUBLE PRECISION DEFAULT 0.0,
    severity_index DOUBLE PRECISION NOT NULL CHECK (severity_index BETWEEN 0.0 AND 10.0),
    data_source VARCHAR(100) DEFAULT 'EM-DAT',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 5. Population & Vulnerable Demographics (WorldPop / BBS)
CREATE TABLE IF NOT EXISTS population_data (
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
);

-- 6. Infrastructure Exposure & Safe Shelters (OSM / OCHA)
CREATE TABLE IF NOT EXISTS infrastructure_data (
    id SERIAL PRIMARY KEY,
    district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
    amenity_type VARCHAR(100) NOT NULL, -- school, hospital, cyclone_shelter
    name VARCHAR(255) NOT NULL,
    lat DOUBLE PRECISION NOT NULL,
    lon DOUBLE PRECISION NOT NULL,
    capacity_people INTEGER DEFAULT 0,
    structural_material VARCHAR(150),
    osm_node_id BIGINT UNIQUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 7. Advanced Climate Assessments (Compounded Physics Math + Gemini Output)
CREATE TABLE IF NOT EXISTS risk_assessments (
    id SERIAL PRIMARY KEY,
    district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
    assessed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    primary_disaster VARCHAR(100) NOT NULL,
    overall_score DOUBLE PRECISION NOT NULL,
    risk_level VARCHAR(50) NOT NULL,
    -- Meteorological Inputs
    rainfall_mm DOUBLE PRECISION NOT NULL,
    temperature_c DOUBLE PRECISION NOT NULL,
    wind_speed_kmh DOUBLE PRECISION NOT NULL,
    river_level_m DOUBLE PRECISION NOT NULL,
    soil_moisture DOUBLE PRECISION NOT NULL,
    historical_records DOUBLE PRECISION NOT NULL,
    -- Five Compounded Physics Hazard Metrics
    flood_score DOUBLE PRECISION NOT NULL,
    cyclone_score DOUBLE PRECISION NOT NULL,
    drought_score DOUBLE PRECISION NOT NULL,
    heatwave_score DOUBLE PRECISION NOT NULL,
    erosion_score DOUBLE PRECISION NOT NULL,
    -- LLM/AIGC Rich Payloads
    reasoning TEXT,
    future_impact_narrative TEXT,
    emergency_alert VARCHAR(150),
    bangla_citizen_advisory TEXT,
    ngo_action_plan_json TEXT, -- array of items
    government_action_plan_json TEXT, -- array of items
    situation_report_json TEXT, -- nested details
    ai_image_prompt TEXT,
    ai_video_prompt TEXT,
    social_campaign_json TEXT,
    press_release_json TEXT,
    scenario_a_json TEXT,
    scenario_b_json TEXT,
    sdg_mapping_json TEXT
);

-- 8. Emergency Alerts Dispatch Log
CREATE TABLE IF NOT EXISTS alerts_log (
    id SERIAL PRIMARY KEY,
    district_id INTEGER REFERENCES districts(id) ON DELETE CASCADE,
    disaster_type VARCHAR(100) NOT NULL,
    risk_level VARCHAR(50) NOT NULL,
    alert_text TEXT NOT NULL,
    channel VARCHAR(50) DEFAULT 'dashboard', -- sms, radio, dashboard
    sent_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create highly optimized indexes for spatial coordinates, recording times, and risk queries
CREATE INDEX IF NOT EXISTS idx_weather_district_time ON weather_data(district_id, recorded_at DESC);
CREATE INDEX IF NOT EXISTS idx_river_district_time ON river_data(district_id, recorded_at DESC);
CREATE INDEX IF NOT EXISTS idx_risk_district_time ON risk_assessments(district_id, assessed_at DESC);
CREATE INDEX IF NOT EXISTS idx_infra_district_amenity ON infrastructure_data(district_id, amenity_type);
CREATE INDEX IF NOT EXISTS idx_alerts_time ON alerts_log(sent_at DESC);
