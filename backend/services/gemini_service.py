# backend/services/gemini_service.py
import os
import json
import requests
from backend.prompts.templates import SYSTEM_INSTRUCTION, AIGC_PROMPT_TEMPLATE

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

def query_gemini_intelligence(region, primary_hazard, overall_score, risk_level, rainfall_mm, temperature_c, wind_speed_kmh, river_level_m, soil_moisture, reasoning):
    """
    Communicates with Gemini 1.5 Flash API in JSON Mode.
    If the API call fails or the key is not defined, it returns a high-fidelity local simulation.
    """
    if GEMINI_API_KEY:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
            prompt = AIGC_PROMPT_TEMPLATE.format(
                region=region,
                primary_hazard=primary_hazard,
                overall_score=overall_score,
                risk_level=risk_level,
                rainfall_mm=rainfall_mm,
                temperature_c=temperature_c,
                wind_speed_kmh=wind_speed_kmh,
                river_level_m=river_level_m,
                soil_moisture=soil_moisture,
                reasoning=reasoning
            )
            
            payload = {
                "contents": [{
                    "parts": [{"text": prompt}]
                }],
                "systemInstruction": {
                    "parts": [{"text": SYSTEM_INSTRUCTION}]
                },
                "generationConfig": {
                    "responseMimeType": "application/json",
                    "temperature": 0.2
                }
            }

            headers = {"Content-Type": "application/json"}
            response = requests.post(url, headers=headers, json=payload, timeout=12)
            
            if response.status_code == 200:
                res_data = response.json()
                text_content = res_data['candidates'][0]['content']['parts'][0]['text']
                # Parse and return
                return json.loads(text_content)
        except Exception as e:
            print(f"Gemini API request failed ({e}). Falling back to local simulation engine.")
    
    # Trigger Local Offline Fallback Generator
    return generate_local_fallback(region, primary_hazard, overall_score, risk_level, rainfall_mm, temperature_c, wind_speed_kmh, river_level_m, soil_moisture)

def generate_local_fallback(region, hazard, score, level, rainfall, temp, wind, river, moisture):
    """
    Generates rich, detailed climate tech simulation data when offline or keyless.
    Dynamically tailored to the selected region and primary hazard.
    """
    # 1. Base details by hazard
    if hazard == "Flood":
        narrative = f"A critical hydrometeorological threat is building in {region}. Rising river levels ({river}m) coupled with excessive rainfall ({rainfall}mm) are threatening to breach protective embankments. The local haor basins are fully saturated, and inundation of critical crop fields is imminent. Community shelters should prepare for high displacement numbers."
        alert = f"ALERT: Severe flood threat in {region}. River level exceeds danger marks. Evacuate to high ground immediately!"
        bangla = f"জরুরি সতর্কবার্তা! {region} জেলায় পানির স্তর বিপদসীমার ওপর দিয়ে প্রবাহিত হচ্ছে। নদী তীরবর্তী এলাকার বাসিন্দাদের অবিলম্বে নিকটস্থ আশ্রয়কেন্দ্রে যাওয়ার জন্য অনুরোধ করা হলো। গবাদিপশু ও শুকনো খাবার নিরাপদ স্থানে রাখুন।"
        ngos = [
            "Deploy emergency mobile water purification units to remote unions.",
            "Distribute dry rations, basic medical supplies, and saline kits to low-lying families.",
            "Establish temporary child-friendly spaces and cattle shelters in secure zones."
        ]
        gov = [
            "Reinforce weak sections of flood protection embankments.",
            "Order voluntary evacuation orders for vulnerable floodplains and low lying haors.",
            "Deploy civil protection and army engineers to support rescue and relief routing."
        ]
        sitrep = {
            "displaced_forecast": int(score * 450),
            "agricultural_impact_hectares": int(score * 180),
            "health_warnings": [
                "High risk of waterborne illnesses (Cholera, Diarrhea) from contaminated wells.",
                "Potential skin infections from standing water.",
                "Accidental drowning risks in flooded drainage lines."
            ]
        }
        img_prompt = f"Photorealistic documentary photograph of a flooded village in {region}, Bangladesh, families moving safely on a wooden boat under a heavy gray rain sky, community resilience, cinematic lighting, highly detailed, 8k resolution, shot on DSLR."
        vid_prompt = f"Cinematic video showing a tracking shot of rising river levels in {region}, followed by local volunteers blowing warning whistles and helping elderly residents evacuate to a concrete cyclone shelter."
        social = [
            f"🚨 EMERGENCY ALERT: Flash flood threat rises in #{region} as rainfall reaches {rainfall}mm. Stay tuned for official updates. #PAGX #Bangladesh",
            "Humanitarian networks are deploying emergency response teams to support evacuation. Help lines are open. #EarlyAction #SDG13",
            "Be prepared, secure valuable documents in plastic bags, and move children/livestock to shelters. #PublicSafety #FloodBD"
        ]
        press = {
            "TITLE": f"MINISTRY ISSUES FLASH FLOOD WARNING FOR {region.upper()} DISTRICT",
            "DATELINE": "Dhaka, Bangladesh",
            "SUMMARY": f"Following a high-level briefing by the PAG-X platform showing a flood hazard score of {score}%, the government has activated local rescue teams.",
            "QUOTE": "We are initiating early actions 48 hours before the peak flood surge to protect lives and secure standing rice crops in the region."
        }
        sca = {
            "economic_loss_crore": int(score * 1.5),
            "lives_affected": int(score * 2500),
            "recovery_time_months": 8,
            "infra_damage_percent": int(score * 0.8),
            "resilience_score": 25
        }
        scb = {
            "economic_loss_crore": int(score * 0.2),
            "lives_affected": int(score * 120),
            "recovery_time_months": 2,
            "infra_damage_percent": int(score * 0.15),
            "resilience_score": 85
        }
        
    elif hazard == "Cyclone":
        narrative = f"A Category-4 storm system is approaching {region} with wind speeds forecast at {wind}km/h. Significant storm surges are anticipated to flood low-lying coastal zones, threatening agricultural soil with saltwater intrusion and damaging local infrastructure. Immediate community action is required to secure roofs and evacuate."
        alert = f"RED ALERT: Tropical Cyclone tracking towards coastal {region}. Winds up to {wind}km/h. Take immediate cover!"
        bangla = f"মহাবিপদ সংকেত! {region} উপকূলে আঘাত হানছে তীব্র ঘূর্ণিঝড়। বাতাসের গতিবেগ ঘণ্টায় {wind} কিলোমিটার ছাড়াতে পারে। সকলকে অবিলম্বে পাকা সাইক্লোন শেল্টারে আশ্রয় নিতে নির্দেশ দেওয়া হচ্ছে।"
        ngos = [
            "Evacuate vulnerable fishing families and secure community radios.",
            "Distribute solar lanterns, high-calorie food biscuits, and clean water bottles.",
            "Pre-position search-and-rescue boats and emergency medical teams."
        ]
        gov = [
            "Issue mandatory evacuation orders for all areas outside embankments.",
            "De-energize local electrical grids to prevent fire and electrocution hazards.",
            "Open all school buildings and cyclone shelters for emergency accommodation."
        ]
        sitrep = {
            "displaced_forecast": int(score * 600),
            "agricultural_impact_hectares": int(score * 220),
            "health_warnings": [
                "Physical trauma from flying structural debris.",
                "Snake bites in inundated coastal zones.",
                "Lack of clean drinking water due to saline intrusion in fresh reservoirs."
            ]
        }
        img_prompt = f"Dramatic wide shot of a concrete cyclone shelter in coastal {region}, Bangladesh, storm clouds rolling in, coconut trees bending under heavy wind gusts, cinematic, National Geographic style."
        vid_prompt = f"Wide drone shot of the coastal line of {region} as massive waves crash against concrete blocks, transitioning to families entering a secure multistory cyclone shelter."
        social = [
            f"🌀 RED ALERT: Cyclone approaching #{region} with severe winds of {wind}km/h. Seek shelter immediately. #CycloneBD #PAGX",
            "Emergency volunteers are on the ground helping coastal communities move to concrete shelters. #SafetyFirst #DisasterRisk",
            "Keep radios tuned to local weather channels. Follow evacuation directives without delay. #PublicHealth #Bangladesh"
        ]
        press = {
            "TITLE": f"EMERGENCY CYCLONE PREPAREDNESS ACTIVATED IN {region.upper()}",
            "DATELINE": "Cox's Bazar, Bangladesh",
            "SUMMARY": "Meteorological sensors indicate severe storm pressure building. Anticipatory systems have triggered early evacuations.",
            "QUOTE": "By mobilizing community emergency responders 24 hours prior to landfall, we aim to achieve zero casualties during the storm."
        }
        sca = {
            "economic_loss_crore": int(score * 2.2),
            "lives_affected": int(score * 3500),
            "recovery_time_months": 12,
            "infra_damage_percent": int(score * 0.9),
            "resilience_score": 15
        }
        scb = {
            "economic_loss_crore": int(score * 0.3),
            "lives_affected": int(score * 80),
            "recovery_time_months": 3,
            "infra_damage_percent": int(score * 0.2),
            "resilience_score": 90
        }

    elif hazard == "Drought":
        narrative = f"A severe prolonged dry spell in {region} is causing agricultural drought conditions. Soil moisture is critically depleted ({moisture}%), leading to crop yellowing and lowering ground water tables. Farmers require irrigation subsidies and drought-tolerant seeds to prevent crop failure."
        alert = f"WARNING: Agricultural Drought intensifying in {region}. Soil moisture critically depleted. Conserve water!"
        bangla = f"খরা সতর্কবার্তা! {region} অঞ্চলে মাটির আর্দ্রতা আশঙ্কাজনকভাবে কমে গেছে। ফসলি জমিতে পরিমিত সেচ দিন এবং পানির অপচয় রোধ করুন। খরা সহনশীল জাতের ফসল চাষ করুন।"
        ngos = [
            "Introduce low-cost drip irrigation systems and solar water pumps.",
            "Host community workshops on soil mulching and conservation techniques.",
            "Distribute alternative livelihood materials to marginal farm households."
        ]
        gov = [
            "Provide power and irrigation subsidies for emergency crop watering.",
            "Distribute drought-resistant seed varieties (BRRI dhan 56/57) to farmers.",
            "Initiate groundwater monitoring and artificial recharge pilot projects."
        ]
        sitrep = {
            "displaced_forecast": int(score * 50),
            "agricultural_impact_hectares": int(score * 400),
            "health_warnings": [
                "Dust-induced respiratory infections and eye irritation.",
                "Heat exhaustion and dehydration among farm laborers.",
                "Malnutrition risk due to potential crop loss."
            ]
        }
        img_prompt = f"Stunning landscape photography of dry cracked earth in {region}, Bangladesh, a lone farmer looking at a small green shoot, hopeful, dramatic light, cinematic, detailed texture."
        vid_prompt = f"Video zooming in on dry soil cracks, panning up to show a farmer setting up a solar-powered drip irrigation system in his field."
        social = [
            f"🌾 DROUGHT ALERT: Severe soil moisture depletion ({moisture}%) in #{region}. Farmers urged to utilize drought-resistant crops. #PAGX #ClimateResilience",
            "PAG-X forecasts indicate agricultural output risk. Promoting sustainable irrigation and water conservation. #SDG13 #DrySeason",
            "Protecting our food security requires anticipatory support for dry-land farmers in Bangladesh. #NoPoverty #SDG1"
        ]
        press = {
            "TITLE": f"AGRICULTURAL DROUGHT ACTION PLAN ANNOUNCED FOR {region.upper()}",
            "DATELINE": "Rajshahi, Bangladesh",
            "SUMMARY": "An extended dry period is stressing local agriculture. The ministry is initiating early irrigation programs.",
            "QUOTE": "Early distribution of drought-tolerant rice and wheat seeds will safeguard agricultural livelihoods for over 50,000 farmers."
        }
        sca = {
            "economic_loss_crore": int(score * 1.8),
            "lives_affected": int(score * 900),
            "recovery_time_months": 6,
            "infra_damage_percent": int(score * 0.1),
            "resilience_score": 40
        }
        scb = {
            "economic_loss_crore": int(score * 0.4),
            "lives_affected": int(score * 30),
            "recovery_time_months": 1.5,
            "infra_damage_percent": int(score * 0.02),
            "resilience_score": 88
        }

    elif hazard == "Heatwave":
        narrative = f"A extreme thermal anomaly is developing in {region}, with temperatures peaking at {temp}°C. The high heat index combined with low humidity poses a critical public health hazard, threatening manual laborers, children, and the elderly. Direct exposure should be avoided."
        alert = f"HEAT ALERT: Extreme temperatures ({temp}°C) in {region}. Limit outdoor activity and stay hydrated!"
        bangla = f"তীব্র তাপদাহ সতর্কবার্তা! {region} অঞ্চলে তাপমাত্রা {temp} ডিগ্রি সেলসিয়াস ছাড়িয়ে গেছে। জরুরি প্রয়োজন ছাড়া দুপুর ১২টা থেকে বিকেল ৪টা পর্যন্ত রোদে যাওয়া এড়িয়ে চলুন।"
        ngos = [
            "Set up public water distribution stations and hydration booths in urban points.",
            "Conduct community health visits to check on vulnerable elderly residents.",
            "Distribute heat advisory materials and ORS packets to manual rickshaw pullers."
        ]
        gov = [
            "Adjust working hours for outdoor workers and construction laborers.",
            "Equip primary healthcare centers with dedicated heat-stroke treatment wards.",
            "Establish cool-roof guidelines and plant urban forests to combat heat islands."
        ]
        sitrep = {
            "displaced_forecast": int(score * 10),
            "agricultural_impact_hectares": int(score * 50),
            "health_warnings": [
                "Critical threat of heat stroke and severe dehydration.",
                "Cardiovascular stress in elderly and compromised populations.",
                "Risk of heat cramps and fatigue for outdoor laborers."
            ]
        }
        img_prompt = f"Wide urban street in {region}, Bangladesh, with shimmering heat haze rising from the road, a rickshaw puller pausing to drink water under a shady tree, documentary style."
        vid_prompt = f"Close up video of water pouring into a glass, panning to show a public heat shelter in Dhaka, with volunteers distributing saline packets."
        social = [
            f"🥵 HEATWAVE ALERT: Temperature reaches {temp}°C in #{region}. Stay indoors during peak hours and drink plenty of water. #PAGX #Heatwave",
            "Setting up local cooling hubs and emergency hydration booths across the region to protect workers. #PublicSafety #SDG3",
            "Urgent actions needed to mitigate urban heat islands. Follow simple health rules to avoid heat stroke. #ClimateAction"
        ]
        press = {
            "TITLE": f"EXTREME HEAT ADVISORY ACTIVE FOR {region.upper()}",
            "DATELINE": "Dhaka, Bangladesh",
            "SUMMARY": "PAG-X registers critical temperature index alerts. Cool centers and medical wards are open.",
            "QUOTE": "We are prioritizing the health of school children and outdoor workers by implementing early cooling advisories."
        }
        sca = {
            "economic_loss_crore": int(score * 0.5),
            "lives_affected": int(score * 1200),
            "recovery_time_months": 2,
            "infra_damage_percent": int(score * 0.05),
            "resilience_score": 50
        }
        scb = {
            "economic_loss_crore": int(score * 0.08),
            "lives_affected": int(score * 50),
            "recovery_time_months": 0.5,
            "infra_damage_percent": int(score * 0.01),
            "resilience_score": 92
        }

    else: # River Erosion
        narrative = f"Critical soil erosion alert along the active riverbank basins of {region}. Swelling river levels ({river}m) are causing heavy bank scouring, threatening local schools, markets, and homes. Temporary geo-bag reinforcements are required to slow structural bank failure."
        alert = f"EROSION ALERT: High river flow causing severe bank erosion in {region}. Evacuate coastal properties!"
        bangla = f"নদী ভাঙন সতর্কবার্তা! {region} এলাকায় নদী ভাঙন তীব্র আকার ধারণ করেছে। ভাঙনপ্রবণ এলাকায় বসবাসকারী পরিবারগুলোকে দ্রুত মালামাল সরিয়ে নেওয়ার পরামর্শ দেওয়া হচ্ছে।"
        ngos = [
            "Assist families in moving houses and domestic items away from unstable banks.",
            "Deploy emergency floating sandbags and bamboo palisades to stabilize critical slopes.",
            "Provide micro-grants to displaced families for rapid relocation support."
        ]
        gov = [
            "Deploy emergency geo-textile bags to reinforce sliding embankments.",
            "Map erosion-prone segments using satellite sensors and warn local populations.",
            "Approve resettlement plans and budget allowances for landless erosion victims."
        ]
        sitrep = {
            "displaced_forecast": int(score * 350),
            "agricultural_impact_hectares": int(score * 90),
            "health_warnings": [
                "Mental stress and trauma from losing ancestral homelands.",
                "Insecure temporary shelter conditions lacking sanitation.",
                "Disruption to regular local health clinics and schools."
            ]
        }
        img_prompt = f"Aerial photography of river erosion in {region}, Bangladesh, muddy water washing away slices of green crop fields and homesteads, raw environmental impact, powerful visual."
        vid_prompt = f"Video showing riverbanks collapsing into the rushing river, followed by local community members filling geo-bags to protect their village."
        social = [
            f"🌊 EROSION WARNING: High river levels ({river}m) trigger bank collapse in #{region}. Structural damage threat is critical. #PAGX #Bangladesh",
            "Emergency relief groups are deploying floating geo-textile bags to support embankment stabilization. #ErosionBD #EarlyAction",
            "Relocating houses before the bank gives way. Anticipatory governance in action in Bangladesh. #SDG11 #ResilientCommunities"
        ]
        press = {
            "TITLE": f"RIVERBANK EROSION MITIGATION INITIATED IN {region.upper()}",
            "DATELINE": "Mymensingh, Bangladesh",
            "SUMMARY": "Severe water flow speed is inducing shoreline erosion. Emergency bank protection is underway.",
            "QUOTE": "Deploying 100,000 geo-bags pre-emptively will slow erosion rates, protecting critical schools and homes from collapsing."
        }
        sca = {
            "economic_loss_crore": int(score * 1.2),
            "lives_affected": int(score * 1500),
            "recovery_time_months": 10,
            "infra_damage_percent": int(score * 0.75),
            "resilience_score": 30
        }
        scb = {
            "economic_loss_crore": int(score * 0.15),
            "lives_affected": int(score * 80),
            "recovery_time_months": 2,
            "infra_damage_percent": int(score * 0.1),
            "resilience_score": 85
        }

    # Common SDG mapping calculations
    sdg_mapping = [
        {
            "sdg_number": 1,
            "impact_score": int(score * 0.95),
            "description": f"Early cash support and safety netting protects vulnerable families in {region} from falling into absolute poverty."
        },
        {
            "sdg_number": 3,
            "impact_score": int(score * 0.85),
            "description": "Pre-positioning hygiene kits and water purifiers directly prevents disease outbreaks and health emergencies."
        },
        {
            "sdg_number": 9,
            "impact_score": int(score * 0.90),
            "description": "Smart, early reinforcement of local dykes and community centers prevents total structural damage."
        },
        {
            "sdg_number": 11,
            "impact_score": int(score * 0.88),
            "description": "Early alerts guide safe evacuations to robust concrete shelters, building climate-safe rural cities."
        },
        {
            "sdg_number": 13,
            "impact_score": int(score * 0.98),
            "description": "PAG-X early warning action pipeline embodies active, adaptive climate response policies."
        }
    ]

    return {
        "disaster_narrative": narrative,
        "emergency_alert": alert,
        "bangla_citizen_advisory": bangla,
        "ngo_action_plan": ngos,
        "government_action_plan": gov,
        "situation_report": sitrep,
        "ai_image_prompt": img_prompt,
        "ai_video_prompt": vid_prompt,
        "social_campaign": social,
        "press_release": press,
        "scenario_a": sca,
        "scenario_b": scb,
        "sdg_mapping": sdg_mapping
    }
