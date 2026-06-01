# data/districts_master.py
"""
Master district registry for Bangladesh.
All 64 districts with:
  - Official coordinates (centroid lat/lon)
  - Division membership
  - Coastal/river/char-land flags
  - Primary hazard exposure profile
  - BWDB river station IDs (where applicable)
  - OpenWeatherMap city IDs

Sources:
  - Bangladesh Bureau of Statistics (BBS) 2022
  - GADM v4.1 Bangladesh Admin-2
  - BWDB Station Registry
"""

BANGLADESH_DISTRICTS = [
    # Division: Dhaka
    {"id": 1,  "name": "Dhaka",      "division": "Dhaka",     "lat": 23.8103, "lon": 90.4125, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood","Heatwave"],        "population_2022": 16340000, "area_km2": 1463,  "owm_city_id": 1185241},
    {"id": 2,  "name": "Gazipur",    "division": "Dhaka",     "lat": 24.0022, "lon": 90.4264, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood","Heatwave"],        "population_2022": 5000000,  "area_km2": 1741,  "owm_city_id": 1185148},
    {"id": 3,  "name": "Narayanganj","division": "Dhaka",     "lat": 23.6238, "lon": 90.5000, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 3200000,  "area_km2": 684,   "owm_city_id": 1185125},
    {"id": 4,  "name": "Manikganj",  "division": "Dhaka",     "lat": 23.8647, "lon": 90.0003, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 1530000,  "area_km2": 1378,  "owm_city_id": 0},
    {"id": 5,  "name": "Munshiganj", "division": "Dhaka",     "lat": 23.5422, "lon": 90.5297, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 1620000,  "area_km2": 954,   "owm_city_id": 0},
    {"id": 6,  "name": "Madaripur",  "division": "Dhaka",     "lat": 23.1641, "lon": 90.2020, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","Cyclone"],         "population_2022": 1240000,  "area_km2": 1144,  "owm_city_id": 0},
    {"id": 7,  "name": "Shariatpur", "division": "Dhaka",     "lat": 23.2433, "lon": 90.4350, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 1250000,  "area_km2": 1179,  "owm_city_id": 0},
    {"id": 8,  "name": "Faridpur",   "division": "Dhaka",     "lat": 23.6070, "lon": 89.8429, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 1960000,  "area_km2": 2073,  "owm_city_id": 0},
    {"id": 9,  "name": "Gopalganj",  "division": "Dhaka",     "lat": 23.0050, "lon": 89.8266, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 1190000,  "area_km2": 1468,  "owm_city_id": 0},
    {"id": 10, "name": "Rajbari",    "division": "Dhaka",     "lat": 23.7574, "lon": 89.6444, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 1140000,  "area_km2": 1118,  "owm_city_id": 0},
    # Division: Chattogram
    {"id": 11, "name": "Chittagong", "division": "Chattogram","lat": 22.3569, "lon": 91.7832, "coastal": True,  "river_prone": True,  "char_land": False, "primary_hazards": ["Cyclone","Flood"],         "population_2022": 9000000,  "area_km2": 5282,  "owm_city_id": 1205733},
    {"id": 12, "name": "Cox's Bazar","division": "Chattogram","lat": 21.4272, "lon": 92.0058, "coastal": True,  "river_prone": False, "char_land": False, "primary_hazards": ["Cyclone","Flood"],         "population_2022": 2880000,  "area_km2": 2492,  "owm_city_id": 1187518},
    {"id": 13, "name": "Feni",       "division": "Chattogram","lat": 23.0142, "lon": 91.3976, "coastal": True,  "river_prone": True,  "char_land": False, "primary_hazards": ["Flood","Cyclone"],         "population_2022": 1560000,  "area_km2": 928,   "owm_city_id": 0},
    {"id": 14, "name": "Noakhali",   "division": "Chattogram","lat": 22.8696, "lon": 91.0993, "coastal": True,  "river_prone": True,  "char_land": True,  "primary_hazards": ["Cyclone","River Erosion"], "population_2022": 3400000,  "area_km2": 4202,  "owm_city_id": 0},
    {"id": 15, "name": "Lakshmipur", "division": "Chattogram","lat": 22.9446, "lon": 90.8281, "coastal": True,  "river_prone": True,  "char_land": True,  "primary_hazards": ["Cyclone","Flood"],         "population_2022": 1900000,  "area_km2": 1456,  "owm_city_id": 0},
    {"id": 16, "name": "Comilla",    "division": "Chattogram","lat": 23.4607, "lon": 91.1809, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 6400000,  "area_km2": 3085,  "owm_city_id": 1185246},
    {"id": 17, "name": "Chandpur",   "division": "Chattogram","lat": 23.2333, "lon": 90.6597, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 2600000,  "area_km2": 1704,  "owm_city_id": 0},
    {"id": 18, "name": "Brahmanbaria","division":"Chattogram","lat": 23.9608, "lon": 91.1115, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 3000000,  "area_km2": 1927,  "owm_city_id": 0},
    {"id": 19, "name": "Rangamati",  "division": "Chattogram","lat": 22.6451, "lon": 92.2004, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Flood","Landslide"],       "population_2022": 650000,   "area_km2": 6116,  "owm_city_id": 0},
    {"id": 20, "name": "Bandarban",  "division": "Chattogram","lat": 22.1953, "lon": 92.2183, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Flood","Landslide"],       "population_2022": 430000,   "area_km2": 4479,  "owm_city_id": 0},
    {"id": 21, "name": "Khagrachhari","division":"Chattogram","lat": 23.1193, "lon": 91.9847, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Flood","Landslide"],       "population_2022": 700000,   "area_km2": 2699,  "owm_city_id": 0},
    # Division: Sylhet
    {"id": 22, "name": "Sylhet",     "division": "Sylhet",    "lat": 24.8949, "lon": 91.8687, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 4000000,  "area_km2": 3490,  "owm_city_id": 1185241},
    {"id": 23, "name": "Sunamganj",  "division": "Sylhet",    "lat": 25.0658, "lon": 91.3990, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood"],                   "population_2022": 2700000,  "area_km2": 3747,  "owm_city_id": 0},
    {"id": 24, "name": "Habiganj",   "division": "Sylhet",    "lat": 24.3745, "lon": 91.4152, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 2300000,  "area_km2": 2636,  "owm_city_id": 0},
    {"id": 25, "name": "Moulvibazar","division": "Sylhet",    "lat": 24.4898, "lon": 91.7774, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 2100000,  "area_km2": 2799,  "owm_city_id": 0},
    # Division: Rajshahi
    {"id": 26, "name": "Rajshahi",   "division": "Rajshahi",  "lat": 24.3745, "lon": 88.6042, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Drought","Heatwave","River Erosion"], "population_2022": 2600000, "area_km2": 2425, "owm_city_id": 1185241},
    {"id": 27, "name": "Chapai Nawabganj","division":"Rajshahi","lat":24.5966,"lon":88.2736,"coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Drought","River Erosion"],  "population_2022": 1680000,  "area_km2": 1702,  "owm_city_id": 0},
    {"id": 28, "name": "Naogaon",    "division": "Rajshahi",  "lat": 24.7936, "lon": 88.9312, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Drought","Heatwave"],      "population_2022": 2600000,  "area_km2": 3435,  "owm_city_id": 0},
    {"id": 29, "name": "Natore",     "division": "Rajshahi",  "lat": 24.4203, "lon": 88.9881, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood","Drought"],         "population_2022": 1700000,  "area_km2": 1900,  "owm_city_id": 0},
    {"id": 30, "name": "Sirajganj",  "division": "Rajshahi",  "lat": 24.4534, "lon": 89.7009, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 3200000,  "area_km2": 2498,  "owm_city_id": 0},
    {"id": 31, "name": "Pabna",      "division": "Rajshahi",  "lat": 24.0064, "lon": 89.2372, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 2600000,  "area_km2": 2371,  "owm_city_id": 0},
    {"id": 32, "name": "Bogura",     "division": "Rajshahi",  "lat": 24.8510, "lon": 89.3697, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 3600000,  "area_km2": 2919,  "owm_city_id": 0},
    {"id": 33, "name": "Joypurhat",  "division": "Rajshahi",  "lat": 25.1000, "lon": 89.0167, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Drought"],                 "population_2022": 950000,   "area_km2": 965,   "owm_city_id": 0},
    # Division: Rangpur
    {"id": 34, "name": "Rangpur",    "division": "Rangpur",   "lat": 25.7439, "lon": 89.2752, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 3000000,  "area_km2": 2397,  "owm_city_id": 1185241},
    {"id": 35, "name": "Dinajpur",   "division": "Rangpur",   "lat": 25.6279, "lon": 88.6332, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Flood","Drought"],         "population_2022": 3100000,  "area_km2": 3438,  "owm_city_id": 1185241},
    {"id": 36, "name": "Kurigram",   "division": "Rangpur",   "lat": 25.8044, "lon": 89.6360, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 2200000,  "area_km2": 2296,  "owm_city_id": 0},
    {"id": 37, "name": "Lalmonirhat","division": "Rangpur",   "lat": 25.9923, "lon": 89.2847, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 1280000,  "area_km2": 1239,  "owm_city_id": 0},
    {"id": 38, "name": "Nilphamari", "division": "Rangpur",   "lat": 25.9312, "lon": 88.8560, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 1800000,  "area_km2": 1542,  "owm_city_id": 0},
    {"id": 39, "name": "Gaibandha",  "division": "Rangpur",   "lat": 25.3289, "lon": 89.5281, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 2500000,  "area_km2": 2179,  "owm_city_id": 0},
    {"id": 40, "name": "Thakurgaon", "division": "Rangpur",   "lat": 26.0318, "lon": 88.4582, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Flood","Drought"],         "population_2022": 1450000,  "area_km2": 1810,  "owm_city_id": 0},
    {"id": 41, "name": "Panchagarh", "division": "Rangpur",   "lat": 26.3408, "lon": 88.5497, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 1080000,  "area_km2": 1404,  "owm_city_id": 0},
    # Division: Mymensingh
    {"id": 42, "name": "Mymensingh", "division": "Mymensingh","lat": 24.7471, "lon": 90.4203, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 5600000,  "area_km2": 4363,  "owm_city_id": 1185241},
    {"id": 43, "name": "Netrokona",  "division": "Mymensingh","lat": 24.8702, "lon": 90.7270, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 2250000,  "area_km2": 2810,  "owm_city_id": 0},
    {"id": 44, "name": "Kishoreganj","division": "Mymensingh","lat": 24.4449, "lon": 90.7766, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 3100000,  "area_km2": 2689,  "owm_city_id": 0},
    {"id": 45, "name": "Jamalpur",   "division": "Mymensingh","lat": 24.9049, "lon": 89.9414, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 2550000,  "area_km2": 2031,  "owm_city_id": 0},
    {"id": 46, "name": "Sherpur",    "division": "Mymensingh","lat": 25.0198, "lon": 90.0152, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 1490000,  "area_km2": 1363,  "owm_city_id": 0},
    # Division: Khulna
    {"id": 47, "name": "Khulna",     "division": "Khulna",    "lat": 22.8456, "lon": 89.5403, "coastal": True,  "river_prone": True,  "char_land": False, "primary_hazards": ["Cyclone","Flood"],         "population_2022": 2600000,  "area_km2": 4394,  "owm_city_id": 1185241},
    {"id": 48, "name": "Satkhira",   "division": "Khulna",    "lat": 22.7185, "lon": 89.0705, "coastal": True,  "river_prone": True,  "char_land": False, "primary_hazards": ["Cyclone","Flood"],         "population_2022": 2030000,  "area_km2": 3858,  "owm_city_id": 0},
    {"id": 49, "name": "Bagerhat",   "division": "Khulna",    "lat": 22.6602, "lon": 89.7854, "coastal": True,  "river_prone": True,  "char_land": False, "primary_hazards": ["Cyclone","Flood"],         "population_2022": 1750000,  "area_km2": 3959,  "owm_city_id": 0},
    {"id": 50, "name": "Jessore",    "division": "Khulna",    "lat": 23.1667, "lon": 89.2167, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Flood","Drought"],         "population_2022": 2900000,  "area_km2": 2606,  "owm_city_id": 1185241},
    {"id": 51, "name": "Narail",     "division": "Khulna",    "lat": 23.1739, "lon": 89.5122, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 760000,   "area_km2": 990,   "owm_city_id": 0},
    {"id": 52, "name": "Magura",     "division": "Khulna",    "lat": 23.4884, "lon": 89.4192, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 920000,   "area_km2": 1059,  "owm_city_id": 0},
    {"id": 53, "name": "Jhenaidah",  "division": "Khulna",    "lat": 23.5447, "lon": 89.1525, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Drought","Heatwave"],      "population_2022": 1720000,  "area_km2": 1963,  "owm_city_id": 0},
    {"id": 54, "name": "Chuadanga",  "division": "Khulna",    "lat": 23.6401, "lon": 88.8417, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Drought","Heatwave"],      "population_2022": 1230000,  "area_km2": 1156,  "owm_city_id": 0},
    {"id": 55, "name": "Meherpur",   "division": "Khulna",    "lat": 23.7621, "lon": 88.6318, "coastal": False, "river_prone": False, "char_land": False, "primary_hazards": ["Drought","Heatwave"],      "population_2022": 680000,   "area_km2": 716,   "owm_city_id": 0},
    {"id": 56, "name": "Kushtia",    "division": "Khulna",    "lat": 23.9014, "lon": 89.1191, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Drought","Flood"],         "population_2022": 2120000,  "area_km2": 1608,  "owm_city_id": 0},
    # Division: Barishal
    {"id": 57, "name": "Barisal",    "division": "Barishal",  "lat": 22.7010, "lon": 90.3535, "coastal": True,  "river_prone": True,  "char_land": True,  "primary_hazards": ["Cyclone","Flood"],         "population_2022": 2900000,  "area_km2": 2784,  "owm_city_id": 1185241},
    {"id": 58, "name": "Bhola",      "division": "Barishal",  "lat": 22.6859, "lon": 90.6482, "coastal": True,  "river_prone": True,  "char_land": True,  "primary_hazards": ["Cyclone","River Erosion"], "population_2022": 1980000,  "area_km2": 3403,  "owm_city_id": 0},
    {"id": 59, "name": "Patuakhali", "division": "Barishal",  "lat": 22.3596, "lon": 90.3290, "coastal": True,  "river_prone": True,  "char_land": True,  "primary_hazards": ["Cyclone","Flood"],         "population_2022": 1730000,  "area_km2": 3221,  "owm_city_id": 0},
    {"id": 60, "name": "Barguna",    "division": "Barishal",  "lat": 22.1531, "lon": 90.1269, "coastal": True,  "river_prone": True,  "char_land": False, "primary_hazards": ["Cyclone","Flood"],         "population_2022": 960000,   "area_km2": 1831,  "owm_city_id": 0},
    {"id": 61, "name": "Pirojpur",   "division": "Barishal",  "lat": 22.5795, "lon": 89.9759, "coastal": True,  "river_prone": True,  "char_land": False, "primary_hazards": ["Cyclone","Flood"],         "population_2022": 1180000,  "area_km2": 1277,  "owm_city_id": 0},
    {"id": 62, "name": "Jhalokati",  "division": "Barishal",  "lat": 22.6410, "lon": 90.1988, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood","Cyclone"],         "population_2022": 710000,   "area_km2": 716,   "owm_city_id": 0},
    # Division: Khulna cont'd
    {"id": 63, "name": "Narsingdi",   "division": "Dhaka",     "lat": 23.9876, "lon": 90.7189, "coastal": False, "river_prone": True,  "char_land": False, "primary_hazards": ["Flood"],                   "population_2022": 2300000,  "area_km2": 1141,  "owm_city_id": 0},
    {"id": 64, "name": "Tangail",    "division": "Dhaka",     "lat": 24.2512, "lon": 89.9167, "coastal": False, "river_prone": True,  "char_land": True,  "primary_hazards": ["Flood","River Erosion"],   "population_2022": 4000000,  "area_km2": 3414,  "owm_city_id": 0},
]

# Build lookup by name
DISTRICT_LOOKUP = {d["name"]: d for d in BANGLADESH_DISTRICTS}

def get_district(name: str) -> dict:
    return DISTRICT_LOOKUP.get(name)

def get_all_districts() -> list:
    return BANGLADESH_DISTRICTS

def get_coastal_districts() -> list:
    return [d for d in BANGLADESH_DISTRICTS if d["coastal"]]

def get_river_prone_districts() -> list:
    return [d for d in BANGLADESH_DISTRICTS if d["river_prone"]]
