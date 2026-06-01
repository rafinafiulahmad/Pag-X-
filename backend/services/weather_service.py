# backend/services/weather_service.py
"""
PAG-X Real Weather Data Service
================================
Integrates live weather telemetry from WeatherAPI (primary)
with a physics-consistent spatial fallback model.

Implements:
  - 15-minute per-district caching (TASK 7)
  - Current conditions + 24h forecast (TASK 2)
  - Source / timestamp / confidence metadata on every response (TASK 8)

Environment:
  WEATHER_API_KEY  — WeatherAPI.com key (optional; fallback activates if absent)
"""

import os
import time
import threading
import urllib.request
import urllib.error
import json
import logging
from datetime import datetime, timezone

logger = logging.getLogger(__name__)

# ─── Cache ────────────────────────────────────────────────────────────────────
# { district_name -> { "data": dict, "cached_at": float } }
_WEATHER_CACHE: dict = {}
_CACHE_LOCK = threading.Lock()
CACHE_TTL_SECONDS = 900  # 15 minutes

# ─── WeatherAPI endpoints ─────────────────────────────────────────────────────
_WEATHERAPI_CURRENT_URL = "http://api.weatherapi.com/v1/current.json"
_WEATHERAPI_FORECAST_URL = "http://api.weatherapi.com/v1/forecast.json"


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _is_cache_fresh(district_name: str) -> bool:
    with _CACHE_LOCK:
        entry = _WEATHER_CACHE.get(district_name)
        if entry and (time.time() - entry["cached_at"]) < CACHE_TTL_SECONDS:
            return True
    return False


def _get_cached(district_name: str) -> dict | None:
    with _CACHE_LOCK:
        entry = _WEATHER_CACHE.get(district_name)
        if entry:
            return entry["data"]
    return None


def _set_cache(district_name: str, data: dict) -> None:
    with _CACHE_LOCK:
        _WEATHER_CACHE[district_name] = {"data": data, "cached_at": time.time()}


# ─── Spatial physics fallback ─────────────────────────────────────────────────
def _physics_fallback(district_name: str, lat: float, lon: float) -> dict:
    """
    Coordinate-aware deterministic weather model.
    Values are grounded in Bangladesh's agroclimatic zones:
      - Northern high-lat districts: higher monsoon rainfall, lower base temp
      - Coastal low-lat districts: higher wind, higher humidity, storm exposure
    Confidence: Medium (75%) — no live telemetry, seasonal model only.
    """
    current_month = datetime.now().month
    is_monsoon = 6 <= current_month <= 9
    is_winter  = current_month in (12, 1, 2)

    is_coastal   = lat < 22.8
    is_northern  = lat > 25.0
    is_haor      = lon > 91.0 and lat > 24.0  # Sylhet haor basin

    # Base temperature (°C)
    base_temp = 22.0 if is_winter else (32.0 if not is_monsoon else 28.5)
    temp = base_temp - (lat - 23.0) * 0.35 + (lon - 90.0) * 0.1
    temp = round(min(max(temp, 10.0), 46.0), 1)

    # Rainfall (mm/day representative)
    if is_monsoon:
        base_rain = 18.0
        if is_haor:      base_rain = 35.0   # Sylhet floodplain
        elif is_northern: base_rain = 28.0  # Brahmaputra corridor
        elif is_coastal:  base_rain = 22.0  # Bay of Bengal influence
    elif is_winter:
        base_rain = 1.5
    else:
        base_rain = 5.5
    rainfall_mm = round(max(base_rain, 0.0), 1)

    # Humidity (%)
    humidity = 88.0 if is_monsoon else (62.0 if is_winter else 72.0)
    if is_coastal: humidity = min(humidity + 8.0, 100.0)
    humidity = round(humidity, 1)

    # Wind speed (km/h)
    wind = 22.0 if is_coastal else 9.0
    if is_monsoon: wind *= 1.4
    wind = round(wind, 1)

    # Next-day forecast estimate (simple delta)
    forecast_rain = round(rainfall_mm * (1.1 if is_monsoon else 0.9), 1)
    forecast_temp_max = round(temp + (2.0 if not is_monsoon else 0.5), 1)
    forecast_temp_min = round(temp - 3.5, 1)

    return {
        "district": district_name,
        "current": {
            "rainfall_mm":     rainfall_mm,
            "temperature_c":   temp,
            "wind_speed_kmh":  wind,
            "humidity_percent": humidity,
        },
        "forecast_24h": {
            "rainfall_mm_expected": forecast_rain,
            "temp_max_c":           forecast_temp_max,
            "temp_min_c":           forecast_temp_min,
        },
        "_meta": {
            "source":           "PAG-X Spatial Physics Model (Fallback)",
            "timestamp":        _now_iso(),
            "confidence_score": "Medium (75%)",
            "fallback_used":    True,
            "api_version":      "2.0",
        },
    }


# ─── Live WeatherAPI fetch ────────────────────────────────────────────────────
def _fetch_from_weatherapi(district_name: str, lat: float, lon: float) -> dict | None:
    """
    Calls WeatherAPI forecast.json (days=2) to retrieve current + 24h forecast
    in a single HTTP request — minimising quota consumption.
    Returns None on any failure so caller can activate fallback.
    """
    api_key = os.getenv("WEATHER_API_KEY", "")
    if not api_key:
        return None

    url = (
        f"{_WEATHERAPI_FORECAST_URL}"
        f"?key={api_key}&q={lat},{lon}&days=2&aqi=no&alerts=no"
    )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "PAG-X/2.0"})
        with urllib.request.urlopen(req, timeout=6) as resp:
            payload = json.loads(resp.read().decode("utf-8"))

        current    = payload.get("current", {})
        forecast_d = payload.get("forecast", {}).get("forecastday", [{}])
        tomorrow   = forecast_d[1].get("day", {}) if len(forecast_d) > 1 else {}

        # Current conditions
        temp_c     = float(current.get("temp_c", 28.0))
        humidity   = float(current.get("humidity", 70.0))
        wind_kph   = float(current.get("wind_kph", 10.0))
        precip_mm  = float(current.get("precip_mm", 0.0))

        # Scale hourly precip to a 24-hour representative value
        cond_text  = current.get("condition", {}).get("text", "").lower()
        if any(w in cond_text for w in ("rain", "shower", "storm", "drizzle")):
            rainfall_mm = round(max(precip_mm * 6.0, 20.0), 1)
        else:
            rainfall_mm = round(precip_mm, 1)

        # 24h forecast
        forecast_rain = float(tomorrow.get("totalprecip_mm", rainfall_mm * 0.9))
        forecast_max  = float(tomorrow.get("maxtemp_c", temp_c + 1.5))
        forecast_min  = float(tomorrow.get("mintemp_c", temp_c - 3.0))

        return {
            "district": district_name,
            "current": {
                "rainfall_mm":      round(rainfall_mm, 1),
                "temperature_c":    round(temp_c, 1),
                "wind_speed_kmh":   round(wind_kph, 1),
                "humidity_percent": round(humidity, 1),
            },
            "forecast_24h": {
                "rainfall_mm_expected": round(forecast_rain, 1),
                "temp_max_c":           round(forecast_max, 1),
                "temp_min_c":           round(forecast_min, 1),
            },
            "_meta": {
                "source":           "WeatherAPI Live Telemetry",
                "timestamp":        _now_iso(),
                "confidence_score": "High (95%)",
                "fallback_used":    False,
                "api_version":      "2.0",
            },
        }

    except urllib.error.URLError as e:
        logger.warning(f"WeatherAPI network error for {district_name}: {e}")
    except (json.JSONDecodeError, KeyError, ValueError) as e:
        logger.warning(f"WeatherAPI parse error for {district_name}: {e}")
    return None


# ─── Public API ───────────────────────────────────────────────────────────────
def fetch_live_weather(district_name: str, lat: float, lon: float) -> dict:
    """
    Primary entry point for all weather data in PAG-X.

    Strategy:
      1. Return cache if fresh (< 15 min old).
      2. Try WeatherAPI (live telemetry, High confidence).
      3. Fall back to physics spatial model (Medium confidence).
      4. Cache result regardless of source.

    Returns a normalised dict with keys:
      district, current{}, forecast_24h{}, _meta{}
    """
    # 1. Cache hit
    if _is_cache_fresh(district_name):
        logger.debug(f"Weather cache hit: {district_name}")
        return _get_cached(district_name)

    # 2. Live API
    result = _fetch_from_weatherapi(district_name, lat, lon)

    # 3. Fallback
    if result is None:
        logger.info(f"Using physics fallback for {district_name}")
        result = _physics_fallback(district_name, lat, lon)

    # 4. Cache
    _set_cache(district_name, result)
    return result


def get_cache_stats() -> dict:
    """Returns cache health metadata for the /api/weather endpoint."""
    with _CACHE_LOCK:
        now = time.time()
        total = len(_WEATHER_CACHE)
        fresh = sum(
            1 for v in _WEATHER_CACHE.values()
            if (now - v["cached_at"]) < CACHE_TTL_SECONDS
        )
    return {
        "total_cached_districts": total,
        "fresh_entries": fresh,
        "stale_entries": total - fresh,
        "cache_ttl_seconds": CACHE_TTL_SECONDS,
    }
