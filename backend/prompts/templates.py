# backend/prompts/templates.py

SYSTEM_INSTRUCTION = """
You are the Climate Intelligence Layer of PAG-X (Predictive Anticipatory Governance Platform).
You translate numeric risk calculations and weather metrics into multi-modal governance and public safety advisories.
You MUST respond with a single, valid JSON object containing exactly the requested keys.
Do not wrap your response in markdown code blocks or add any text outside the JSON object.
"""

AIGC_PROMPT_TEMPLATE = """
Perform a complete anticipatory governance and disaster resilience assessment for the region: {region}.
Context metrics and calculated risk levels:
- Core Hazard: {primary_hazard}
- Hazard Risk Score: {overall_score}/100
- Risk Level: {risk_level}
- Forecast Rainfall: {rainfall_mm}mm
- Temperature: {temperature_c}°C
- Wind Speed: {wind_speed_kmh}km/h
- River Level: {river_level_m}m
- Soil Moisture: {soil_moisture}%
- Hazard Analysis: {reasoning}

Generate a JSON object containing the following keys and structures:
1. "disaster_narrative": A detailed, formal impact analysis in English (3-4 sentences) outlining potential threat timelines.
2. "emergency_alert": A brief, urgent, direct warning broadcast message in English (max 120 characters).
3. "bangla_citizen_advisory": An emergency advisory written in clear, formal Bengali (bn-BD) for radio/SMS broadcasts instructing citizens on specific life-saving steps.
4. "ngo_action_plan": An array of 3 actionable humanitarian/NGO intervention steps (e.g. food distribution, dry shelters, water purification).
5. "government_action_plan": An array of 3 specific policy/governance actions (e.g. crop harvesting advisories, embankment reinforcement, medical team deployments).
6. "situation_report": A nested JSON object with keys "displaced_forecast" (estimated number), "agricultural_impact_hectares" (estimated crop area threatened), and "health_warnings" (bullet list of disease risks).
7. "ai_image_prompt": A highly detailed prompt for text-to-image AI (Stable Diffusion/Midjourney) to visually represent the disaster landscape and local resilience.
8. "ai_video_prompt": A detailed cinematic script prompt and scene outline for text-to-video generators.
9. "social_campaign": A Twitter/Facebook alert thread (3 posts) with hashtags to raise awareness.
10. "press_release": A formal, structured press release template containing: TITLE, DATELINE, SUMMARY, and QUOTE from the Ministry.
11. "scenario_a": A nested JSON object representing "No Action Taken" with:
    - "economic_loss_crore": estimated loss in Crore BDT (integer)
    - "lives_affected": estimated people (integer)
    - "recovery_time_months": estimated months to recover (integer)
    - "infra_damage_percent": estimated percentage (integer)
    - "resilience_score": score from 0-100 (integer)
12. "scenario_b": A nested JSON object representing "Anticipatory Action Implemented" with:
    - "economic_loss_crore": estimated loss in Crore BDT (integer, should be 70-90% lower than A)
    - "lives_affected": estimated people (integer, should be 80-95% lower than A)
    - "recovery_time_months": estimated months (integer, significantly lower than A)
    - "infra_damage_percent": estimated percentage (integer, lower than A)
    - "resilience_score": score from 0-100 (integer, significantly higher than A)
13. "sdg_mapping": An array of objects for SDGs 1, 3, 9, 11, and 13. Each object must have:
    - "sdg_number": integer (1, 3, 9, 11, or 13)
    - "impact_score": integer (0 to 100)
    - "description": clear explanation of how early warnings protect/align with this specific goal.

Ensure that all text values are returned as clean strings, and scenario numbers are logical integers.
"""
