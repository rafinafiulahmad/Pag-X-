# backend/demo/scenarios.py

DEMO_DISTRICTS = {
    "Kurigram": {
        "region": "Kurigram",
        "primary_hazard": "Flood",
        "rainfall_mm": 390.0,
        "temperature_c": 24.5,
        "wind_speed_kmh": 12.0,
        "river_level_m": 12.5,
        "soil_moisture": 92.0,
        "historical_records": 9.0
    },
    "Sylhet": {
        "region": "Sylhet",
        "primary_hazard": "Flood",
        "rainfall_mm": 480.0,
        "temperature_c": 22.0,
        "wind_speed_kmh": 10.0,
        "river_level_m": 13.8,
        "soil_moisture": 96.0,
        "historical_records": 8.0
    },
    "Sunamganj": {
        "region": "Sunamganj",
        "primary_hazard": "Flood",
        "rainfall_mm": 350.0,
        "temperature_c": 23.5,
        "wind_speed_kmh": 15.0,
        "river_level_m": 11.4,
        "soil_moisture": 90.0,
        "historical_records": 8.0
    },
    "Cox's Bazar": {
        "region": "Cox's Bazar",
        "primary_hazard": "Cyclone",
        "rainfall_mm": 280.0,
        "temperature_c": 28.0,
        "wind_speed_kmh": 220.0,
        "river_level_m": 6.8,
        "soil_moisture": 82.0,
        "historical_records": 9.0
    },
    "Dhaka": {
        "region": "Dhaka",
        "primary_hazard": "Heatwave",
        "rainfall_mm": 2.0,
        "temperature_c": 42.5,
        "wind_speed_kmh": 8.0,
        "river_level_m": 2.5,
        "soil_moisture": 14.0,
        "historical_records": 7.0
    },
    "Mymensingh": {
        "region": "Mymensingh",
        "primary_hazard": "River Erosion",
        "rainfall_mm": 180.0,
        "temperature_c": 28.0,
        "wind_speed_kmh": 14.0,
        "river_level_m": 10.8,
        "soil_moisture": 88.0,
        "historical_records": 8.0
    },
    "Rajshahi": {
        "region": "Rajshahi",
        "primary_hazard": "Drought",
        "rainfall_mm": 0.0,
        "temperature_c": 39.0,
        "wind_speed_kmh": 11.0,
        "river_level_m": 1.2,
        "soil_moisture": 8.0,
        "historical_records": 8.0
    }
}

def get_demo_scenario(district_name):
    return DEMO_DISTRICTS.get(district_name)
