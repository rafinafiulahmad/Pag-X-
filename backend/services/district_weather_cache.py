# backend/services/district_weather_cache.py
"""
PAG-X District Weather Cache
=============================
Maps all 64 Bangladesh districts to live weather readings.
Runs a background refresh thread every 15 minutes so API
routes always return near-instant responses.

Usage:
    from backend.services.district_weather_cache import get_district_weather, prime_cache

    # On startup (optional but recommended):
    prime_cache()   # non-blocking, starts background thread

    # In any route:
    weather = get_district_weather("Kurigram")
"""

import threading
import logging
import time
from datetime import datetime, timezone

logger = logging.getLogger(__name__)

# ─── District coordinate registry ────────────────────────────────────────────
# Inline snapshot of all 64 districts with (lat, lon) — avoids circular imports
# with data/districts_master.py which sits outside the backend package.
DISTRICT_COORDS: list[dict] = [
    # Division: Dhaka
    {"name": "Dhaka",             "lat": 23.8103, "lon": 90.4125, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Gazipur",           "lat": 24.0022, "lon": 90.4264, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Narayanganj",       "lat": 23.6238, "lon": 90.5000, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Manikganj",         "lat": 23.8647, "lon": 90.0003, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Munshiganj",        "lat": 23.5422, "lon": 90.5297, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Madaripur",         "lat": 23.1641, "lon": 90.2020, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Shariatpur",        "lat": 23.2433, "lon": 90.4350, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Faridpur",          "lat": 23.6070, "lon": 89.8429, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Gopalganj",         "lat": 23.0050, "lon": 89.8266, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Rajbari",           "lat": 23.7574, "lon": 89.6444, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    # Division: Chattogram
    {"name": "Chittagong",        "lat": 22.3569, "lon": 91.7832, "division": "Chattogram", "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Cox's Bazar",       "lat": 21.4272, "lon": 92.0058, "division": "Chattogram", "coastal": True,  "river_prone": False, "primary_hazard": "Cyclone"},
    {"name": "Feni",              "lat": 23.0142, "lon": 91.3976, "division": "Chattogram", "coastal": True,  "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Noakhali",          "lat": 22.8696, "lon": 91.0993, "division": "Chattogram", "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Lakshmipur",        "lat": 22.9446, "lon": 90.8281, "division": "Chattogram", "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Comilla",           "lat": 23.4607, "lon": 91.1809, "division": "Chattogram", "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Chandpur",          "lat": 23.2333, "lon": 90.6597, "division": "Chattogram", "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Brahmanbaria",      "lat": 23.9608, "lon": 91.1115, "division": "Chattogram", "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Rangamati",         "lat": 22.6451, "lon": 92.2004, "division": "Chattogram", "coastal": False, "river_prone": False, "primary_hazard": "Flood"},
    {"name": "Bandarban",         "lat": 22.1953, "lon": 92.2183, "division": "Chattogram", "coastal": False, "river_prone": False, "primary_hazard": "Flood"},
    {"name": "Khagrachhari",      "lat": 23.1193, "lon": 91.9847, "division": "Chattogram", "coastal": False, "river_prone": False, "primary_hazard": "Flood"},
    # Division: Sylhet
    {"name": "Sylhet",            "lat": 24.8949, "lon": 91.8687, "division": "Sylhet",     "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Sunamganj",         "lat": 25.0658, "lon": 91.3990, "division": "Sylhet",     "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Habiganj",          "lat": 24.3745, "lon": 91.4152, "division": "Sylhet",     "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Moulvibazar",       "lat": 24.4898, "lon": 91.7774, "division": "Sylhet",     "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    # Division: Rajshahi
    {"name": "Rajshahi",          "lat": 24.3745, "lon": 88.6042, "division": "Rajshahi",   "coastal": False, "river_prone": True,  "primary_hazard": "Drought"},
    {"name": "Chapai Nawabganj",  "lat": 24.5966, "lon": 88.2736, "division": "Rajshahi",   "coastal": False, "river_prone": True,  "primary_hazard": "Drought"},
    {"name": "Naogaon",           "lat": 24.7936, "lon": 88.9312, "division": "Rajshahi",   "coastal": False, "river_prone": False, "primary_hazard": "Drought"},
    {"name": "Natore",            "lat": 24.4203, "lon": 88.9881, "division": "Rajshahi",   "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Sirajganj",         "lat": 24.4534, "lon": 89.7009, "division": "Rajshahi",   "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Pabna",             "lat": 24.0064, "lon": 89.2372, "division": "Rajshahi",   "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Bogura",            "lat": 24.8510, "lon": 89.3697, "division": "Rajshahi",   "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Joypurhat",         "lat": 25.1000, "lon": 89.0167, "division": "Rajshahi",   "coastal": False, "river_prone": False, "primary_hazard": "Drought"},
    # Division: Rangpur
    {"name": "Rangpur",           "lat": 25.7439, "lon": 89.2752, "division": "Rangpur",    "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Dinajpur",          "lat": 25.6279, "lon": 88.6332, "division": "Rangpur",    "coastal": False, "river_prone": False, "primary_hazard": "Flood"},
    {"name": "Kurigram",          "lat": 25.8044, "lon": 89.6360, "division": "Rangpur",    "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Lalmonirhat",       "lat": 25.9923, "lon": 89.2847, "division": "Rangpur",    "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Nilphamari",        "lat": 25.9312, "lon": 88.8560, "division": "Rangpur",    "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Gaibandha",         "lat": 25.3289, "lon": 89.5281, "division": "Rangpur",    "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Thakurgaon",        "lat": 26.0318, "lon": 88.4582, "division": "Rangpur",    "coastal": False, "river_prone": False, "primary_hazard": "Flood"},
    {"name": "Panchagarh",        "lat": 26.3408, "lon": 88.5497, "division": "Rangpur",    "coastal": False, "river_prone": False, "primary_hazard": "Flood"},
    # Division: Mymensingh
    {"name": "Mymensingh",        "lat": 24.7471, "lon": 90.4203, "division": "Mymensingh", "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Netrokona",         "lat": 24.8702, "lon": 90.7270, "division": "Mymensingh", "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Kishoreganj",       "lat": 24.4449, "lon": 90.7766, "division": "Mymensingh", "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Jamalpur",          "lat": 24.9049, "lon": 89.9414, "division": "Mymensingh", "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Sherpur",           "lat": 25.0198, "lon": 90.0152, "division": "Mymensingh", "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    # Division: Khulna
    {"name": "Khulna",            "lat": 22.8456, "lon": 89.5403, "division": "Khulna",     "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Satkhira",          "lat": 22.7185, "lon": 89.0705, "division": "Khulna",     "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Bagerhat",          "lat": 22.6602, "lon": 89.7854, "division": "Khulna",     "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Jessore",           "lat": 23.1667, "lon": 89.2167, "division": "Khulna",     "coastal": False, "river_prone": False, "primary_hazard": "Flood"},
    {"name": "Narail",            "lat": 23.1739, "lon": 89.5122, "division": "Khulna",     "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Magura",            "lat": 23.4884, "lon": 89.4192, "division": "Khulna",     "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
    {"name": "Jhenaidah",         "lat": 23.5447, "lon": 89.1525, "division": "Khulna",     "coastal": False, "river_prone": False, "primary_hazard": "Drought"},
    {"name": "Chuadanga",         "lat": 23.6401, "lon": 88.8417, "division": "Khulna",     "coastal": False, "river_prone": False, "primary_hazard": "Drought"},
    {"name": "Meherpur",          "lat": 23.7621, "lon": 88.6318, "division": "Khulna",     "coastal": False, "river_prone": False, "primary_hazard": "Drought"},
    {"name": "Kushtia",           "lat": 23.9014, "lon": 89.1215, "division": "Khulna",     "coastal": False, "river_prone": True,  "primary_hazard": "Drought"},
    # Division: Barishal
    {"name": "Barisal",           "lat": 22.7010, "lon": 90.3535, "division": "Barishal",   "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Bhola",             "lat": 22.6863, "lon": 90.6482, "division": "Barishal",   "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Patuakhali",        "lat": 22.3600, "lon": 90.3298, "division": "Barishal",   "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Pirojpur",          "lat": 22.5796, "lon": 89.9759, "division": "Barishal",   "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Jhalokati",         "lat": 22.6402, "lon": 90.1988, "division": "Barishal",   "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    {"name": "Barguna",           "lat": 22.0955, "lon": 90.1218, "division": "Barishal",   "coastal": True,  "river_prone": True,  "primary_hazard": "Cyclone"},
    # Division: Dhaka cont'd
    {"name": "Tangail",           "lat": 24.2512, "lon": 89.9167, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "River Erosion"},
    {"name": "Narsingdi",         "lat": 23.9876, "lon": 90.7189, "division": "Dhaka",      "coastal": False, "river_prone": True,  "primary_hazard": "Flood"},
]

# Quick lookup by name
_COORDS_BY_NAME: dict[str, dict] = {d["name"]: d for d in DISTRICT_COORDS}

# ─── Live weather map ─────────────────────────────────────────────────────────
# { district_name -> weather_dict }  (populated by prime_cache / background thread)
_LIVE_MAP: dict[str, dict] = {}
_MAP_LOCK = threading.Lock()
_REFRESH_INTERVAL = 900  # seconds
_primed = False
_bg_thread: threading.Thread | None = None


def get_district_weather(district_name: str) -> dict | None:
    """
    Return the latest cached weather for a district.
    Falls back to a single on-demand fetch if the district is not yet in the map.
    Returns None if district_name is unknown.
    """
    meta = _COORDS_BY_NAME.get(district_name)
    if meta is None:
        return None

    with _MAP_LOCK:
        cached = _LIVE_MAP.get(district_name)
    if cached:
        return cached

    # On-demand fetch for districts not yet primed
    from backend.services.weather_service import fetch_live_weather
    result = fetch_live_weather(district_name, meta["lat"], meta["lon"])
    with _MAP_LOCK:
        _LIVE_MAP[district_name] = result
    return result


def get_all_district_weather() -> list[dict]:
    """Return the full weather snapshot for all 64 districts."""
    with _MAP_LOCK:
        return list(_LIVE_MAP.values())


def get_district_meta(district_name: str) -> dict | None:
    """Return coordinate and vulnerability metadata for a district."""
    return _COORDS_BY_NAME.get(district_name)


def _refresh_all() -> None:
    """Fetch weather for all 64 districts. Called on startup and every 15 min."""
    from backend.services.weather_service import fetch_live_weather

    logger.info(f"PAG-X WeatherCache: refreshing all {len(DISTRICT_COORDS)} districts…")
    refreshed = 0
    for d in DISTRICT_COORDS:
        try:
            result = fetch_live_weather(d["name"], d["lat"], d["lon"])
            with _MAP_LOCK:
                _LIVE_MAP[d["name"]] = result
            refreshed += 1
        except Exception as e:
            logger.warning(f"Weather refresh failed for {d['name']}: {e}")

    logger.info(f"PAG-X WeatherCache: refreshed {refreshed}/{len(DISTRICT_COORDS)} districts.")


def _background_loop() -> None:
    """Infinite loop that refreshes weather data every REFRESH_INTERVAL seconds."""
    while True:
        try:
            _refresh_all()
        except Exception as e:
            logger.error(f"Background refresh error: {e}")
        time.sleep(_REFRESH_INTERVAL)


def prime_cache(blocking: bool = False) -> None:
    """
    Start the district weather cache.
    Call once from backend/app.py on startup.
    blocking=True makes the first fetch synchronous (useful for testing).
    """
    global _primed, _bg_thread
    if _primed:
        return

    _primed = True
    if blocking:
        _refresh_all()
    else:
        _bg_thread = threading.Thread(target=_background_loop, daemon=True, name="WeatherCacheRefresh")
        _bg_thread.start()
        logger.info("PAG-X WeatherCache: background refresh thread started.")
