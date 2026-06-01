# backend/services/risk_engine.py

def get_risk_level(score):
    if score >= 75.0:
        return "Critical"
    elif score >= 50.0:
        return "High"
    elif score >= 25.0:
        return "Moderate"
    elif score >= 10.0:
        return "Low"
    else:
        return "Safe"

def calculate_multi_hazards(rainfall_mm, temperature_c, wind_speed_kmh, river_level_m, soil_moisture, historical_records):
    """
    Computes scores (0-100) for five specific climate hazards:
    1. Flood
    2. Cyclone
    3. Drought
    4. Heatwave
    5. River Erosion
    """
    # Clip inputs to logical limits to prevent overflow
    rainfall = min(max(float(rainfall_mm), 0.0), 1000.0)
    temp = min(max(float(temperature_c), -10.0), 60.0)
    wind = min(max(float(wind_speed_kmh), 0.0), 400.0)
    river = min(max(float(river_level_m), 0.0), 30.0)
    moisture = min(max(float(soil_moisture), 0.0), 100.0)
    hist = min(max(float(historical_records), 0.0), 10.0)

    # 1. Flood Risk Score
    # Saturated soil, high rainfall, and elevated river levels
    flood_base = (min(rainfall / 350.0, 1.0) * 45.0) + (min(river / 14.0, 1.0) * 45.0) + (min(moisture / 100.0, 1.0) * 10.0)
    flood_score = (flood_base * 0.85) + ((hist / 10.0) * 15.0)
    flood_score = min(max(flood_score, 0.0), 100.0)

    # 2. Cyclone Risk Score
    # Extreme wind speed combined with storm rainfall
    cyclone_base = (min(wind / 260.0, 1.0) * 75.0) + (min(rainfall / 300.0, 1.0) * 25.0)
    cyclone_score = (cyclone_base * 0.85) + ((hist / 10.0) * 15.0)
    cyclone_score = min(max(cyclone_score, 0.0), 100.0)

    # 3. Drought Risk Score
    # Low soil moisture, lack of rain, and high temperature evaporation
    moisture_deficit = max(100.0 - moisture, 0.0)
    rainfall_deficit = max(100.0 - (rainfall / 35.0) * 100.0, 0.0)
    temp_factor = max(temp - 25.0, 0.0) / 20.0 # evaporation trigger
    drought_base = (moisture_deficit * 0.5) + (rainfall_deficit * 0.3) + (min(temp_factor, 1.0) * 20.0)
    drought_score = (drought_base * 0.80) + ((hist / 10.0) * 20.0)
    drought_score = min(max(drought_score, 0.0), 100.0)

    # 4. Heatwave Risk Score
    # Searing temperatures coupled with dry soil
    if temp >= 35.0:
        heat_base = 50.0 + ((temp - 35.0) / (48.0 - 35.0) * 40.0) + (max(100.0 - moisture, 0.0) / 100.0 * 10.0)
    else:
        heat_base = (max(temp - 15.0, 0.0) / 20.0 * 40.0)
    heat_score = (heat_base * 0.90) + ((hist / 10.0) * 10.0)
    heat_score = min(max(heat_score, 0.0), 100.0)

    # 5. River Erosion Risk Score
    # High water volume speeds, scouring saturated riverbanks
    erosion_base = (min(river / 12.0, 1.0) * 60.0) + (min(rainfall / 350.0, 1.0) * 40.0)
    erosion_score = (erosion_base * 0.80) + ((hist / 10.0) * 20.0)
    erosion_score = min(max(erosion_score, 0.0), 100.0)

    return {
        "Flood": round(flood_score, 1),
        "Cyclone": round(cyclone_score, 1),
        "Drought": round(drought_score, 1),
        "Heatwave": round(heat_score, 1),
        "River Erosion": round(erosion_score, 1)
    }

def generate_risk_reasoning(region, hazards, rainfall_mm, temperature_c, wind_speed_kmh, river_level_m, soil_moisture):
    """
    Analyzes hazard scores and weather parameters to formulate human-readable,
    explainable scientific reasoning about the risk levels.
    """
    max_hazard = max(hazards, key=hazards.get)
    max_score = hazards[max_hazard]
    level = get_risk_level(max_score)

    reasoning = ""
    if max_hazard == "Flood":
        reasoning = f"Flood risk is {level} ({max_score}%) in {region} due to compounding heavy forecast rainfall ({rainfall_mm}mm) and elevated river discharge levels ({river_level_m}m) raising local water channels above warnings lines."
    elif max_hazard == "Cyclone":
        reasoning = f"Cyclone danger is {level} ({max_score}%) in coastal {region} driven by severe convective offshore pressure systems yielding extreme wind vectors ({wind_speed_kmh}km/h) and heavy precipitation."
    elif max_hazard == "Drought":
        reasoning = f"Drought warning is {level} ({max_score}%) in agricultural {region} arising from a severe soil moisture deficit ({soil_moisture}% saturation) and prolonged rainfall deficits."
    elif max_hazard == "Heatwave":
        reasoning = f"Heatwave indicator is {level} ({max_score}%) in urban {region} because maximum local temperatures have climbed to {temperature_c}°C coupled with dry soil and low atmospheric cooling."
    elif max_hazard == "River Erosion":
        reasoning = f"River Erosion risk is {level} ({max_score}%) along the banks of {region} driven by high river levels ({river_level_m}m) causing intense hydraulic shear stress and structural slope failure on saturated soils."

    return max_hazard, max_score, level, reasoning
