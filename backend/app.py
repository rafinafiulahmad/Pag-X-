# backend/app.py
import os
import sys
import time
import logging
import hashlib
import json
from datetime import datetime
from flask import Flask, request, jsonify
import jwt
import bcrypt

# Setup import path for services and models
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from backend.models.db import init_db, get_db_connection
from backend.services.risk_engine import calculate_multi_hazards, generate_risk_reasoning
from backend.services.gemini_service import query_gemini_intelligence
from backend.demo.scenarios import get_demo_scenario

# Initialise logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)

# JWT Configuration
_JWT_ENV = os.environ.get("JWT_SECRET")
if not _JWT_ENV:
    import secrets
    JWT_SECRET = secrets.token_hex(32)
    logger.warning("🚨 SECURITY WARNING: 'JWT_SECRET' environment variable not set. Generating a dynamic random key for this session to resolve SEC-01.")
else:
    JWT_SECRET = _JWT_ENV

# 1. Simple In-Memory Rate Limiting
# Stores ip -> [timestamp1, timestamp2, ...]
ip_request_tracker = {}
RATE_LIMIT_MAX = 60 # requests
RATE_LIMIT_WINDOW = 60 # seconds

def check_rate_limit(ip_address):
    now = time.time()
    if ip_address not in ip_request_tracker:
        ip_request_tracker[ip_address] = [now]
        return True
    
    # Filter timestamps older than the window
    timestamps = [t for t in ip_request_tracker[ip_address] if now - t < RATE_LIMIT_WINDOW]
    ip_request_tracker[ip_address] = timestamps

    if len(timestamps) >= RATE_LIMIT_MAX:
        return False
    
    ip_request_tracker[ip_address].append(now)
    return True

# 2. In-Memory Assessment Caching
# key: hashed inputs string -> value: AIGC assessment result payload
assessment_cache = {}

def get_cache_key(region, inputs):
    # Create unique hash key based on inputs
    payload_str = f"{region}_{inputs['rainfall_mm']}_{inputs['temperature_c']}_{inputs['wind_speed_kmh']}_{inputs['river_level_m']}_{inputs['soil_moisture_percent']}_{inputs['historical_records']}"
    return hashlib.sha256(payload_str.encode()).hexdigest()

# Middleware for rate limiting and CORS preflights
@app.before_request
def handle_before_request():
    # CORS Flight check handler
    if request.method == "OPTIONS":
        return "", 204
        
    # Rate Limiting check
    ip = request.remote_addr
    if not check_rate_limit(ip):
        logger.warning(f"Rate limit exceeded by IP: {ip}")
        return jsonify({"error": "Too many requests. Please try again after 60 seconds."}), 429

# Inject CORS headers globally
@app.after_request
def apply_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS, PUT, DELETE"
    return response

# Error Handler
@app.errorhandler(Exception)
def handle_exception(e):
    logger.error(f"Server exception triggered: {e}", exc_info=True)
    return jsonify({"error": "An internal server error occurred.", "details": str(e)}), 500

# Authentication Decorator
def token_required(f):
    def decorator(*args, **kwargs):
        token = None
        if "Authorization" in request.headers:
            auth_header = request.headers["Authorization"]
            if auth_header.startswith("Bearer "):
                token = auth_header.split(" ")[1]
        
        if not token:
            return jsonify({"error": "Access token is missing."}), 401
        
        try:
            data = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
            # Inject user data
            request.user_info = data
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token has expired."}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Token is invalid."}), 401
            
        return f(*args, **kwargs)
    decorator.__name__ = f.__name__
    return decorator

# --- API ROUTES ---

@app.route("/api/auth/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    username = data.get("username", "").strip()
    password = data.get("password", "")
    role = data.get("role", "viewer")
    full_name = data.get("full_name", "")
    organization = data.get("organization", "")

    if not username or not password:
        return jsonify({"error": "Username and password are required."}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    if cursor.fetchone():
        conn.close()
        return jsonify({"error": "Username already exists."}), 400

    password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    cursor.execute("""
    INSERT INTO users (username, password_hash, role, full_name, organization)
    VALUES (?, ?, ?, ?, ?)
    """, (username, password_hash, role, full_name, organization))
    
    conn.commit()
    conn.close()
    logger.info(f"New user registered: {username} ({role})")
    return jsonify({"message": "Registration successful."}), 201

@app.route("/api/auth/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    username = data.get("username", "").strip()
    password = data.get("password", "")

    if not username or not password:
        return jsonify({"error": "Username and password are required."}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()

    if not user or not bcrypt.checkpw(password.encode('utf-8'), user["password_hash"].encode('utf-8')):
        return jsonify({"error": "Invalid username or password."}), 401

    # Generate token (expires in 24 hours)
    token = jwt.encode({
        "user_id": user["id"],
        "username": user["username"],
        "role": user["role"],
        "exp": time.time() + 86400
    }, JWT_SECRET, algorithm="HS256")

    # Update last login
    conn = get_db_connection()
    conn.cursor().execute("UPDATE users SET last_login = ? WHERE id = ?", (datetime.utcnow().isoformat(), user["id"]))
    conn.commit()
    conn.close()

    logger.info(f"User logged in: {username}")
    return jsonify({
        "token": token,
        "user": {
            "username": user["username"],
            "role": user["role"],
            "full_name": user["full_name"],
            "organization": user["organization"]
        }
    })

@app.route("/api/risk/assess", methods=["POST"])
@token_required
def assess_risk():
    data = request.get_json() or {}
    
    # 1. Validation & Constraint check
    region = data.get("region", "").strip()
    if not region:
        return jsonify({"error": "Region field is required."}), 400
        
    try:
        inputs = {
            "rainfall_mm": float(data.get("rainfall_mm", 0)),
            "temperature_c": float(data.get("temperature_c", 25)),
            "wind_speed_kmh": float(data.get("wind_speed_kmh", 0)),
            "river_level_m": float(data.get("river_level_m", 0)),
            "soil_moisture_percent": float(data.get("soil_moisture_percent", 50)),
            "historical_records": float(data.get("historical_records", 5))
        }
    except ValueError:
        return jsonify({"error": "All meteorological parameters must be numeric."}), 400

    # Range restrictions
    if not (0 <= inputs["rainfall_mm"] <= 1000):
        return jsonify({"error": "Rainfall must be between 0 and 1000 mm."}), 400
    if not (-10 <= inputs["temperature_c"] <= 60):
        return jsonify({"error": "Temperature must be between -10 and 60 °C."}), 400
    if not (0 <= inputs["wind_speed_kmh"] <= 400):
        return jsonify({"error": "Wind speed must be between 0 and 400 km/h."}), 400
    if not (0 <= inputs["river_level_m"] <= 30):
        return jsonify({"error": "River level must be between 0 and 30 meters."}), 400
    if not (0 <= inputs["soil_moisture_percent"] <= 100):
        return jsonify({"error": "Soil moisture must be between 0 and 100%."}), 400
    if not (0 <= inputs["historical_records"] <= 10):
        return jsonify({"error": "Historical disaster index must be between 0 and 10."}), 400

    # 2. Cache Lookup
    cache_key = get_cache_key(region, inputs)
    if cache_key in assessment_cache:
        logger.info(f"Retrieving cached assessment for {region}")
        return jsonify(assessment_cache[cache_key])

    # 3. Risk Engine calculations
    hazards = calculate_multi_hazards(
        inputs["rainfall_mm"],
        inputs["temperature_c"],
        inputs["wind_speed_kmh"],
        inputs["river_level_m"],
        inputs["soil_moisture_percent"],
        inputs["historical_records"]
    )
    
    primary_hazard, overall_score, risk_level, reasoning = generate_risk_reasoning(
        region,
        hazards,
        inputs["rainfall_mm"],
        inputs["temperature_c"],
        inputs["wind_speed_kmh"],
        inputs["river_level_m"],
        inputs["soil_moisture_percent"]
    )

    # 4. Gemini AI/Fallback query
    aigc = query_gemini_intelligence(
        region,
        primary_hazard,
        overall_score,
        risk_level,
        inputs["rainfall_mm"],
        inputs["temperature_c"],
        inputs["wind_speed_kmh"],
        inputs["river_level_m"],
        inputs["soil_moisture_percent"],
        reasoning
    )

    # Assemble response
    payload = {
        "region": region,
        "primary_disaster": primary_hazard,
        "overall_score": overall_score,
        "risk_level": risk_level,
        "flood_score": hazards["Flood"],
        "cyclone_score": hazards["Cyclone"],
        "drought_score": hazards["Drought"],
        "heatwave_score": hazards["Heatwave"],
        "erosion_score": hazards["River Erosion"],
        "reasoning": reasoning,
        "inputs": inputs,
        "aigc": aigc
    }

    # Save to db
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO risk_assessments (
        region, primary_disaster, overall_score, risk_level,
        rainfall_mm, temperature_c, wind_speed_kmh, river_level_m, soil_moisture, historical_records,
        flood_score, cyclone_score, drought_score, heatwave_score, erosion_score, reasoning,
        future_impact_narrative, emergency_alert, bangla_citizen_advisory, ngo_action_plan, government_action_plan,
        situation_report, ai_image_prompt, ai_video_prompt, social_campaign, press_release,
        scenario_a_json, scenario_b_json, sdg_mapping_json
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        region, primary_hazard, overall_score, risk_level,
        inputs["rainfall_mm"], inputs["temperature_c"], inputs["wind_speed_kmh"], inputs["river_level_m"], inputs["soil_moisture_percent"], inputs["historical_records"],
        hazards["Flood"], hazards["Cyclone"], hazards["Drought"], hazards["Heatwave"], hazards["River Erosion"], reasoning,
        aigc["disaster_narrative"],
        aigc["emergency_alert"],
        aigc["bangla_citizen_advisory"],
        json.dumps(aigc["ngo_action_plan"]),
        json.dumps(aigc["government_action_plan"]),
        json.dumps(aigc["situation_report"]),
        aigc["ai_image_prompt"],
        aigc["ai_video_prompt"],
        json.dumps(aigc["social_campaign"]),
        json.dumps(aigc["press_release"]),
        json.dumps(aigc["scenario_a"]),
        json.dumps(aigc["scenario_b"]),
        json.dumps(aigc["sdg_mapping"])
    ))

    # Also log alert to alerts_log table if severity is High or Critical
    if risk_level in ["High", "Critical"]:
        cursor.execute("""
        INSERT INTO alerts_log (region, disaster_type, risk_level, alert_text, channel)
        VALUES (?, ?, ?, ?, 'sms')
        """, (region, primary_hazard, risk_level, aigc["disaster_narrative"]))
        cursor.execute("""
        INSERT INTO alerts_log (region, disaster_type, risk_level, alert_text, channel)
        VALUES (?, ?, ?, ?, 'dashboard')
        """, (region, primary_hazard, risk_level, aigc["emergency_alert"]))

    conn.commit()
    conn.close()

    # Cache payload
    assessment_cache[cache_key] = payload

    logger.info(f"Assessed risk for {region}. Primary hazard: {primary_hazard} ({risk_level})")
    return jsonify(payload)

@app.route("/api/risk/history", methods=["GET"])
def get_history():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM risk_assessments ORDER BY assessed_at DESC LIMIT 50")
    rows = cursor.fetchall()
    conn.close()

    history = []
    for r in rows:
        history.append({
            "id": r["id"],
            "region": r["region"],
            "primary_disaster": r["primary_disaster"],
            "overall_score": r["overall_score"],
            "risk_level": r["risk_level"],
            "flood_score": r["flood_score"],
            "cyclone_score": r["cyclone_score"],
            "drought_score": r["drought_score"],
            "heatwave_score": r["heatwave_score"],
            "erosion_score": r["erosion_score"],
            "reasoning": r["reasoning"],
            "inputs": {
                "rainfall_mm": r["rainfall_mm"],
                "temperature_c": r["temperature_c"],
                "wind_speed_kmh": r["wind_speed_kmh"],
                "river_level_m": r["river_level_m"],
                "soil_moisture_percent": r["soil_moisture"],
                "historical_records": r["historical_records"]
            },
            "aigc": {
                "disaster_narrative": r["future_impact_narrative"],
                "emergency_alert": r["emergency_alert"],
                "bangla_citizen_advisory": r["bangla_citizen_advisory"],
                "ngo_action_plan": json.loads(r["ngo_action_plan"]) if r["ngo_action_plan"] else [],
                "government_action_plan": json.loads(r["government_action_plan"]) if r["government_action_plan"] else [],
                "situation_report": json.loads(r["situation_report"]) if r["situation_report"] else {},
                "ai_image_prompt": r["ai_image_prompt"],
                "ai_video_prompt": r["ai_video_prompt"],
                "social_campaign": json.loads(r["social_campaign"]) if r["social_campaign"] else [],
                "press_release": json.loads(r["press_release"]) if r["press_release"] else {},
                "scenario_a": json.loads(r["scenario_a_json"]) if r["scenario_a_json"] else {},
                "scenario_b": json.loads(r["scenario_b_json"]) if r["scenario_b_json"] else {},
                "sdg_mapping": json.loads(r["sdg_mapping_json"]) if r["sdg_mapping_json"] else []
            },
            "assessed_at": r["assessed_at"]
        })
    return jsonify(history)

@app.route("/api/alerts", methods=["GET"])
def get_alerts():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM alerts_log ORDER BY sent_at DESC LIMIT 30")
    rows = cursor.fetchall()
    conn.close()

    alerts = []
    for r in rows:
        alerts.append({
            "id": r["id"],
            "region": r["region"],
            "disaster_type": r["disaster_type"],
            "risk_level": r["risk_level"],
            "alert_text": r["alert_text"],
            "channel": r["channel"],
            "sent_at": r["sent_at"]
        })
    return jsonify(alerts)

@app.route("/api/demo/trigger", methods=["POST"])
def trigger_demo():
    data = request.get_json() or {}
    district_name = data.get("district", "").strip()
    scenario_info = get_demo_scenario(district_name)
    
    if not scenario_info:
        return jsonify({"error": f"Demo scenario for district '{district_name}' not found."}), 404

    # Calculate hazard scores
    hazards = calculate_multi_hazards(
        scenario_info["rainfall_mm"],
        scenario_info["temperature_c"],
        scenario_info["wind_speed_kmh"],
        scenario_info["river_level_m"],
        scenario_info["soil_moisture"],
        scenario_info["historical_records"]
    )
    
    primary_hazard, overall_score, risk_level, reasoning = generate_risk_reasoning(
        district_name,
        hazards,
        scenario_info["rainfall_mm"],
        scenario_info["temperature_c"],
        scenario_info["wind_speed_kmh"],
        scenario_info["river_level_m"],
        scenario_info["soil_moisture"]
    )

    aigc = query_gemini_intelligence(
        district_name,
        primary_hazard,
        overall_score,
        risk_level,
        scenario_info["rainfall_mm"],
        scenario_info["temperature_c"],
        scenario_info["wind_speed_kmh"],
        scenario_info["river_level_m"],
        scenario_info["soil_moisture"],
        reasoning
    )

    payload = {
        "region": district_name,
        "primary_disaster": primary_hazard,
        "overall_score": overall_score,
        "risk_level": risk_level,
        "flood_score": hazards["Flood"],
        "cyclone_score": hazards["Cyclone"],
        "drought_score": hazards["Drought"],
        "heatwave_score": hazards["Heatwave"],
        "erosion_score": hazards["River Erosion"],
        "reasoning": reasoning,
        "inputs": {
            "rainfall_mm": scenario_info["rainfall_mm"],
            "temperature_c": scenario_info["temperature_c"],
            "wind_speed_kmh": scenario_info["wind_speed_kmh"],
            "river_level_m": scenario_info["river_level_m"],
            "soil_moisture_percent": scenario_info["soil_moisture"],
            "historical_records": scenario_info["historical_records"]
        },
        "aigc": aigc
    }

    # Save to db
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO risk_assessments (
        region, primary_disaster, overall_score, risk_level,
        rainfall_mm, temperature_c, wind_speed_kmh, river_level_m, soil_moisture, historical_records,
        flood_score, cyclone_score, drought_score, heatwave_score, erosion_score, reasoning,
        future_impact_narrative, emergency_alert, bangla_citizen_advisory, ngo_action_plan, government_action_plan,
        situation_report, ai_image_prompt, ai_video_prompt, social_campaign, press_release,
        scenario_a_json, scenario_b_json, sdg_mapping_json
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        district_name, primary_hazard, overall_score, risk_level,
        scenario_info["rainfall_mm"], scenario_info["temperature_c"], scenario_info["wind_speed_kmh"], scenario_info["river_level_m"], scenario_info["soil_moisture"], scenario_info["historical_records"],
        hazards["Flood"], hazards["Cyclone"], hazards["Drought"], hazards["Heatwave"], hazards["River Erosion"], reasoning,
        aigc["disaster_narrative"],
        aigc["emergency_alert"],
        aigc["bangla_citizen_advisory"],
        json.dumps(aigc["ngo_action_plan"]),
        json.dumps(aigc["government_action_plan"]),
        json.dumps(aigc["situation_report"]),
        aigc["ai_image_prompt"],
        aigc["ai_video_prompt"],
        json.dumps(aigc["social_campaign"]),
        json.dumps(aigc["press_release"]),
        json.dumps(aigc["scenario_a"]),
        json.dumps(aigc["scenario_b"]),
        json.dumps(aigc["sdg_mapping"])
    ))

    # Log alerts
    if risk_level in ["High", "Critical"]:
        cursor.execute("""
        INSERT INTO alerts_log (region, disaster_type, risk_level, alert_text, channel)
        VALUES (?, ?, ?, ?, 'sms')
        """, (district_name, primary_hazard, risk_level, aigc["disaster_narrative"]))
        cursor.execute("""
        INSERT INTO alerts_log (region, disaster_type, risk_level, alert_text, channel)
        VALUES (?, ?, ?, ?, 'dashboard')
        """, (district_name, primary_hazard, risk_level, aigc["emergency_alert"]))

    conn.commit()
    conn.close()

    logger.info(f"Demo event triggered for {district_name}: {primary_hazard} ({risk_level})")
    return jsonify(payload)

# ─── Phase 2: Real-Data Endpoints ─────────────────────────────────────────────
# Imports are deferred here to avoid circular dependencies and keep the existing
# code above this line completely unchanged.

try:
    from backend.services.district_weather_cache import (
        get_district_weather as _get_dw,
        get_all_district_weather as _get_all_dw,
        get_district_meta as _get_dm,
        DISTRICT_COORDS as _DC,
        prime_cache as _prime,
    )
    from backend.services.real_risk_engine import (
        calculate_real_risk as _calc_real_risk,
        get_all_districts_risk_snapshot as _all_snapshots,
    )
    from backend.services.weather_service import get_cache_stats as _cache_stats
    _PHASE2_AVAILABLE = True
except ImportError as _e:
    logger.warning(f"Phase 2 services not available: {_e}")
    _PHASE2_AVAILABLE = False


@app.route("/api/weather", methods=["GET"])
def get_weather():
    """
    GET /api/weather?district=Kurigram

    Returns live weather + 24h forecast for a single district.
    Includes full data provenance metadata (TASK 8).

    Query params:
        district (str, required) — district name in English
        all      (bool, optional) — if "true", returns all 64 districts (snapshot)

    Response shape:
        {
          "district": str,
          "current": { rainfall_mm, temperature_c, wind_speed_kmh, humidity_percent },
          "forecast_24h": { rainfall_mm_expected, temp_max_c, temp_min_c },
          "_meta": { source, timestamp, confidence_score, fallback_used, api_version },
          "cache_stats": { ... }   # only when all=true
        }
    """
    if not _PHASE2_AVAILABLE:
        return jsonify({"error": "Real-data services not initialised."}), 503

    all_districts = request.args.get("all", "false").lower() == "true"

    if all_districts:
        data = _get_all_dw()
        stats = _cache_stats()
        return jsonify({"districts": data, "cache_stats": stats, "count": len(data)})

    district = request.args.get("district", "").strip()
    if not district:
        return jsonify({"error": "Query parameter 'district' is required."}), 400

    meta = _get_dm(district)
    if meta is None:
        return jsonify({"error": f"District '{district}' not found in registry."}), 404

    result = _get_dw(district)
    if result is None:
        return jsonify({"error": "Weather data unavailable."}), 503

    return jsonify(result)


@app.route("/api/districts", methods=["GET"])
def get_districts():
    """
    GET /api/districts
    GET /api/districts?risk=true   — include real-time risk snapshot per district

    Returns metadata for all 64 Bangladesh districts.
    Optionally enriches with real-time risk assessment (slower).

    Response shape:
        {
          "districts": [
            {
              "name": str, "division": str, "lat": float, "lon": float,
              "coastal": bool, "river_prone": bool, "primary_hazard": str,
              "risk_snapshot": { ... }   # only when risk=true
            }
          ],
          "count": 64,
          "_meta": { timestamp, api_version }
        }
    """
    if not _PHASE2_AVAILABLE:
        return jsonify({"error": "Real-data services not initialised."}), 503

    include_risk = request.args.get("risk", "false").lower() == "true"

    districts_out = []
    if include_risk:
        snapshots = _all_snapshots()
        snap_map = {s["name"]: s for s in snapshots}
        for d in _DC:
            entry = dict(d)
            entry["risk_snapshot"] = snap_map.get(d["name"])
            districts_out.append(entry)
    else:
        districts_out = list(_DC)

    return jsonify({
        "districts": districts_out,
        "count": len(districts_out),
        "_meta": {
            "timestamp":   datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
            "api_version": "2.0",
            "source":      "PAG-X District Registry (BBS 2022 + GADM v4.1)",
        },
    })


@app.route("/api/risk", methods=["GET"])
def get_real_risk():
    """
    GET /api/risk?district=Kurigram

    Returns a real-data risk assessment combining:
      - Live weather (WeatherAPI or physics fallback)
      - Historical exposure index (EM-DAT CRED)
      - Geographic vulnerability multipliers

    This endpoint does NOT replace POST /api/risk/assess.
    It provides a read-only, no-auth, real-data snapshot.

    Response shape:
        {
          "district": str,
          "primary_disaster": str,
          "overall_score": float,
          "risk_level": str,
          "hazard_scores": { flood, cyclone, drought, heatwave, river_erosion },
          "live_weather": { ... },
          "forecast_24h": { ... },
          "historical_exposure_index": float,
          "reasoning": str,
          "geographic_flags": { coastal, river_prone },
          "_meta": { source, timestamp, confidence_score, ... }
        }
    """
    if not _PHASE2_AVAILABLE:
        return jsonify({"error": "Real-data services not initialised."}), 503

    district = request.args.get("district", "").strip()
    if not district:
        return jsonify({"error": "Query parameter 'district' is required."}), 400

    result = _calc_real_risk(district)
    if result is None:
        return jsonify({"error": f"District '{district}' not found in registry."}), 404

    return jsonify(result)


if __name__ == "__main__":
    init_db()

    # ── Prime the 64-district weather cache in background (Phase 2) ──
    if _PHASE2_AVAILABLE:
        try:
            _prime(blocking=False)
            logger.info("PAG-X Phase 2: District weather cache priming started.")
        except Exception as e:
            logger.warning(f"Weather cache prime failed (non-fatal): {e}")

    port = int(os.environ.get("PORT", 5001))
    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug_mode)

