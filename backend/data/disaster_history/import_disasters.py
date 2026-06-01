#!/usr/bin/env python3
"""
backend/data/disaster_history/import_disasters.py
==================================================
Import EM-DAT historical disaster records into the PAG-X database.

Computes a per-district historical_exposure_index (0.0-10.0) from
event frequency and severity, which replaces the hardcoded `9.0`
value in demo scenarios.

Usage:
    python -m backend.data.disaster_history.import_disasters

Or from the project root:
    python app.py --seed-disasters
"""

import json
import os
import sys
import sqlite3
from datetime import datetime, timezone

# Allow running from project root
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from backend.models.db import get_db_connection

# ─── Load JSON files ──────────────────────────────────────────────────────────
_HERE = os.path.dirname(__file__)

def _load(filename: str) -> dict:
    path = os.path.join(_HERE, filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# ─── District name → DB id resolver ──────────────────────────────────────────
def _get_or_create_district_id(cursor, district_name: str, is_postgres: bool) -> int | None:
    """
    Look up a district by name in the districts table.
    Returns None if not found (prevents orphan disaster records).
    """
    cursor.execute("SELECT id FROM districts WHERE name = ?", (district_name,))
    row = cursor.fetchone()
    if row:
        return row[0] if not is_postgres else row["id"]
    return None


# ─── Exposure index computation ───────────────────────────────────────────────
def compute_exposure_index(events_for_district: list[dict]) -> float:
    """
    Weighted rolling average of historical exposure for a district.

    Formula:
        exposure = clamp(
            sum(severity_index × recency_weight) / len(events),
            0.0, 10.0
        )

    recency_weight: events in last 10 years → 1.5×; last 25 years → 1.2×; else 1.0×
    """
    if not events_for_district:
        return 0.0

    current_year = datetime.now().year
    total = 0.0
    for ev in events_for_district:
        age = current_year - ev["year"]
        weight = 1.5 if age <= 10 else (1.2 if age <= 25 else 1.0)
        total += ev["severity_index"] * weight

    raw = total / len(events_for_district)
    return round(min(max(raw, 0.0), 10.0), 2)


# ─── Build district → events mapping ─────────────────────────────────────────
def _build_district_event_map() -> dict[str, list[dict]]:
    floods   = _load("floods.json")
    cyclones = _load("cyclones.json")
    droughts = _load("droughts.json")

    district_events: dict[str, list[dict]] = {}

    def _register(event: dict):
        for d_name in event.get("districts_affected", []):
            if d_name not in district_events:
                district_events[d_name] = []
            district_events[d_name].append(event)

    for ev in floods.get("events", []):
        _register(ev)

    for ev in cyclones.get("events", []):
        _register(ev)

    for ev in droughts.get("drought_events", []):
        _register(ev)

    for ev in droughts.get("heatwave_events", []):
        _register(ev)

    return district_events


# ─── Main import ──────────────────────────────────────────────────────────────
def import_all(verbose: bool = True) -> dict:
    """
    Insert all historical disaster records into disaster_history table.
    Also computes and returns the per-district exposure index map.

    Returns:
        { "district_name": exposure_index, ... }
    """
    district_events = _build_district_event_map()
    conn = get_db_connection()
    cursor = conn.cursor()
    is_postgres = not isinstance(conn, sqlite3.Connection)
    now = datetime.now(timezone.utc).isoformat()

    floods   = _load("floods.json")
    cyclones = _load("cyclones.json")
    droughts = _load("droughts.json")

    inserted = 0
    skipped  = 0

    def _insert(event: dict, disaster_type: str):
        nonlocal inserted, skipped
        for d_name in event.get("districts_affected", []):
            d_id = _get_or_create_district_id(cursor, d_name, is_postgres)
            if d_id is None:
                skipped += 1
                continue
            cursor.execute("""
                INSERT OR IGNORE INTO disaster_history
                    (district_id, disaster_type, year, month,
                     lives_affected, economic_loss_crore, severity_index, data_source)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                d_id,
                disaster_type,
                event.get("year"),
                event.get("month"),
                event.get("lives_lost", event.get("deaths_heat_related", 0)),
                round((event.get("economic_loss_usd_million", 0) * 8.5) / 10.0, 2),  # USD M → BDT Crore (approx)
                event.get("severity_index", 5.0),
                event.get("data_source", "EM-DAT CRED"),
            ))
            inserted += 1

    for ev in floods.get("events", []):
        _insert(ev, "Flood")

    for ev in cyclones.get("events", []):
        _insert(ev, "Cyclone")

    for ev in droughts.get("drought_events", []):
        _insert(ev, "Drought")

    for ev in droughts.get("heatwave_events", []):
        _insert(ev, "Heatwave")

    conn.commit()
    conn.close()

    # Compute exposure index per district
    exposure_map = {
        d_name: compute_exposure_index(events)
        for d_name, events in district_events.items()
    }

    if verbose:
        print(f"✅ Disaster import complete: {inserted} records inserted, {skipped} skipped (district not in DB).")
        print(f"📊 Exposure indices computed for {len(exposure_map)} districts.")
        for name, idx in sorted(exposure_map.items(), key=lambda x: -x[1])[:10]:
            print(f"   {name:20s}  →  {idx:.2f}")

    return exposure_map


# ─── Exposure index API ───────────────────────────────────────────────────────
_EXPOSURE_CACHE: dict[str, float] | None = None

def get_exposure_index(district_name: str) -> float:
    """
    Returns the pre-computed historical exposure index (0.0-10.0) for a district.
    Falls back to 5.0 (moderate) if district has no recorded events.
    """
    global _EXPOSURE_CACHE
    if _EXPOSURE_CACHE is None:
        district_events = _build_district_event_map()
        _EXPOSURE_CACHE = {
            d: compute_exposure_index(evs)
            for d, evs in district_events.items()
        }
    return _EXPOSURE_CACHE.get(district_name, 5.0)


if __name__ == "__main__":
    import_all(verbose=True)
