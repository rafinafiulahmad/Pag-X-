// frontend/src/data/districts.js
/**
 * Master district registry for the PAG-X Frontend.
 * Synchronized with backend/data/districts_master.py for all 64 administrative districts.
 * Includes geographic coordinates, divisions, population metrics, area, and Bangla translations.
 */

export const DISTRICTS = [
  { id: 1,  name: "Dhaka",          bn: "ঢাকা",          division: "Dhaka",      lat: 23.8103, lon: 90.4125, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Heatwave",      population: 16340000, area: 1463 },
  { id: 2,  name: "Gazipur",        bn: "গাজীপুর",        division: "Dhaka",      lat: 24.0022, lon: 90.4264, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Heatwave",      population: 5000000,  area: 1741 },
  { id: 3,  name: "Narayanganj",    bn: "নারায়ণগঞ্জ",     division: "Dhaka",      lat: 23.6238, lon: 90.5000, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 3200000,  area: 684  },
  { id: 4,  name: "Manikganj",      bn: "মানিকগঞ্জ",      division: "Dhaka",      lat: 23.8647, lon: 90.0003, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 1530000,  area: 1378 },
  { id: 5,  name: "Munshiganj",     bn: "মুন্সীগঞ্জ",      division: "Dhaka",      lat: 23.5422, lon: 90.5297, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 1620000,  area: 954  },
  { id: 6,  name: "Madaripur",      bn: "মাদারীপুর",      division: "Dhaka",      lat: 23.1641, lon: 90.2020, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Flood",         population: 1240000,  area: 1144 },
  { id: 7,  name: "Shariatpur",     bn: "শরীয়তপুর",      division: "Dhaka",      lat: 23.2433, lon: 90.4350, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 1250000,  area: 1179 },
  { id: 8,  name: "Faridpur",       bn: "ফরিদপুর",        division: "Dhaka",      lat: 23.6070, lon: 89.8429, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 1960000,  area: 2073 },
  { id: 9,  name: "Gopalganj",      bn: "গোপালগঞ্জ",      division: "Dhaka",      lat: 23.0050, lon: 89.8266, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 1190000,  area: 1468 },
  { id: 10, name: "Rajbari",        bn: "রাজবাড়ী",       division: "Dhaka",      lat: 23.7574, lon: 89.6444, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 1140000,  area: 1118 },
  { id: 11, name: "Chittagong",     bn: "চট্টগ্রাম",       division: "Chattogram", lat: 22.3569, lon: 91.7832, coastal: true,  river_prone: true,  char_land: false, primary_hazard: "Cyclone",       population: 9000000,  area: 5282 },
  { id: 12, name: "Cox's Bazar",    bn: "কক্সবাজার",      division: "Chattogram", lat: 21.4272, lon: 92.0058, coastal: true,  river_prone: false, char_land: false, primary_hazard: "Cyclone",       population: 2880000,  area: 2492 },
  { id: 13, name: "Feni",           bn: "ফেনী",          division: "Chattogram", lat: 23.0142, lon: 91.3976, coastal: true,  river_prone: true,  char_land: false, primary_hazard: "Cyclone",       population: 1560000,  area: 928  },
  { id: 14, name: "Noakhali",       bn: "নোয়াখালী",      division: "Chattogram", lat: 22.8696, lon: 91.0993, coastal: true,  river_prone: true,  char_land: true,  primary_hazard: "Cyclone",       population: 3400000,  area: 4202 },
  { id: 15, name: "Lakshmipur",     bn: "লক্ষ্মীপুর",      division: "Chattogram", lat: 22.9446, lon: 90.8281, coastal: true,  river_prone: true,  char_land: true,  primary_hazard: "Cyclone",       population: 1900000,  area: 1456 },
  { id: 16, name: "Comilla",        bn: "কুমিল্লা",       division: "Chattogram", lat: 23.4607, lon: 91.1809, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 6400000,  area: 3085 },
  { id: 17, name: "Chandpur",       bn: "চাঁদপুর",        division: "Chattogram", lat: 23.2333, lon: 90.6597, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 2600000,  area: 1704 },
  { id: 18, name: "Brahmanbaria",   bn: "ব্রাহ্মণবাড়িয়া", division: "Chattogram", lat: 23.9608, lon: 91.1115, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 3000000,  area: 1927 },
  { id: 19, name: "Rangamati",      bn: "রাঙ্গামাটি",      division: "Chattogram", lat: 22.6451, lon: 92.2004, coastal: false, river_prone: false, char_land: false, primary_hazard: "Flood",         population: 650000,   area: 6116 },
  { id: 20, name: "Bandarban",      bn: "বান্দরবান",      division: "Chattogram", lat: 22.1953, lon: 92.2183, coastal: false, river_prone: false, char_land: false, primary_hazard: "Flood",         population: 430000,   area: 4479 },
  { id: 21, name: "Khagrachhari",   bn: "খাগড়াছড়ি",      division: "Chattogram", lat: 23.1193, lon: 91.9847, coastal: false, river_prone: false, char_land: false, primary_hazard: "Flood",         population: 700000,   area: 2699 },
  { id: 22, name: "Sylhet",         bn: "সিলেট",          division: "Sylhet",     lat: 24.8949, lon: 91.8687, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 4000000,  area: 3490 },
  { id: 23, name: "Sunamganj",      bn: "সুনামগঞ্জ",      division: "Sylhet",     lat: 25.0658, lon: 91.3990, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Flood",         population: 2700000,  area: 3747 },
  { id: 24, name: "Habiganj",       bn: "হবিগঞ্জ",        division: "Sylhet",     lat: 24.3745, lon: 91.4152, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 2300000,  area: 2636 },
  { id: 25, name: "Moulvibazar",    bn: "মৌলভীবাজার",     division: "Sylhet",     lat: 24.4898, lon: 91.7774, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 2100000,  area: 2799 },
  { id: 26, name: "Rajshahi",       bn: "রাজশাহী",        division: "Rajshahi",   lat: 24.3745, lon: 88.6042, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Drought",       population: 2600000,  area: 2425 },
  { id: 27, name: "Chapai Nawabganj", bn: "চাঁপাইনবাবগঞ্জ", division: "Rajshahi",   lat: 24.5966, lon: 88.2736, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Drought",       population: 1680000,  area: 1702 },
  { id: 28, name: "Naogaon",        bn: "নওগাঁ",          division: "Rajshahi",   lat: 24.7936, lon: 88.9312, coastal: false, river_prone: false, char_land: false, primary_hazard: "Drought",       population: 2600000,  area: 3435 },
  { id: 29, name: "Natore",         bn: "নাটোর",          division: "Rajshahi",   lat: 24.4203, lon: 88.9881, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Drought",       population: 1700000,  area: 1900 },
  { id: 30, name: "Sirajganj",      bn: "সিরাজগঞ্জ",      division: "Rajshahi",   lat: 24.4534, lon: 89.7009, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Flood",         population: 3200000,  area: 2498 },
  { id: 31, name: "Pabna",          bn: "পাবনা",          division: "Rajshahi",   lat: 24.0064, lon: 89.2372, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Flood",         population: 2600000,  area: 2371 },
  { id: 32, name: "Bogura",         bn: "বগুড়া",          division: "Rajshahi",   lat: 24.8510, lon: 89.3697, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Flood",         population: 3600000,  area: 2919 },
  { id: 33, name: "Joypurhat",      bn: "জয়পুরহাট",       division: "Rajshahi",   lat: 25.1000, lon: 89.0167, coastal: false, river_prone: false, char_land: false, primary_hazard: "Drought",       population: 950000,   area: 965  },
  { id: 34, name: "Rangpur",        bn: "রংপুর",          division: "Rangpur",    lat: 25.7439, lon: 89.2752, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Flood",         population: 3000000,  area: 2397 },
  { id: 35, name: "Dinajpur",       bn: "দিনাজপুর",        division: "Rangpur",    lat: 25.6279, lon: 88.6332, coastal: false, river_prone: false, char_land: false, primary_hazard: "Drought",       population: 3100000,  area: 3438 },
  { id: 36, name: "Kurigram",       bn: "কুড়িগ্রাম",      division: "Rangpur",    lat: 25.8044, lon: 89.6360, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Flood",         population: 2200000,  area: 2296 },
  { id: 37, name: "Lalmonirhat",    bn: "লালমনিরহাট",     division: "Rangpur",    lat: 25.9923, lon: 89.2847, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Flood",         population: 1280000,  area: 1239 },
  { id: 38, name: "Nilphamari",     bn: "নীলফামারী",      division: "Rangpur",    lat: 25.9312, lon: 88.8560, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 1800000,  area: 1542 },
  { id: 39, name: "Gaibandha",      bn: "গাইবান্ধা",      division: "Rangpur",    lat: 25.3289, lon: 89.5281, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "Flood",         population: 2500000,  area: 2179 },
  { id: 40, name: "Thakurgaon",     bn: "ঠাকুরগাঁও",      division: "Rangpur",    lat: 26.0318, lon: 88.4582, coastal: false, river_prone: false, char_land: false, primary_hazard: "Drought",       population: 1450000,  area: 1810 },
  { id: 41, name: "Panchagarh",     bn: "পঞ্চগড়",        division: "Rangpur",    lat: 26.3408, lon: 88.5497, coastal: false, river_prone: false, char_land: false, primary_hazard: "Flood",         population: 1080000,  area: 1404 },
  { id: 42, name: "Mymensingh",     bn: "ময়মনসিংহ",      division: "Mymensingh", lat: 24.7471, lon: 90.4203, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 5600000,  area: 4363 },
  { id: 43, name: "Netrokona",      bn: "নেত্রকোনা",      division: "Mymensingh", lat: 24.8702, lon: 90.7270, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 2250000,  area: 2810 },
  { id: 44, name: "Kishoreganj",     bn: "কিশোরগঞ্জ",      division: "Mymensingh", lat: 24.4449, lon: 90.7766, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 3100000,  area: 2689 },
  { id: 45, name: "Jamalpur",       bn: "জামালপুর",      division: "Mymensingh", lat: 24.9049, lon: 89.9414, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 2550000,  area: 2031 },
  { id: 46, name: "Sherpur",        bn: "শেরপুর",        division: "Mymensingh", lat: 25.0198, lon: 90.0152, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 1490000,  area: 1363 },
  { id: 47, name: "Khulna",         bn: "খুলনা",          division: "Khulna",     lat: 22.8456, lon: 89.5403, coastal: true,  river_prone: true,  char_land: false, primary_hazard: "Cyclone",       population: 2600000,  area: 4394 },
  { id: 48, name: "Satkhira",       bn: "সাতক্ষীরা",      division: "Khulna",     lat: 22.7185, lon: 89.0705, coastal: true,  river_prone: true,  char_land: false, primary_hazard: "Cyclone",       population: 2030000,  area: 3858 },
  { id: 49, name: "Bagerhat",       bn: "বাগেরহাট",      division: "Khulna",     lat: 22.6602, lon: 89.7854, coastal: true,  river_prone: true,  char_land: false, primary_hazard: "Cyclone",       population: 1750000,  area: 3959 },
  { id: 50, name: "Jessore",        bn: "যশোর",          division: "Khulna",     lat: 23.1667, lon: 89.2167, coastal: false, river_prone: false, char_land: false, primary_hazard: "Flood",         population: 2900000,  area: 2606 },
  { id: 51, name: "Narail",         bn: "নড়াইল",        division: "Khulna",     lat: 23.1739, lon: 89.5122, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 760000,   area: 990  },
  { id: 52, name: "Magura",         bn: "মাগুরা",        division: "Khulna",     lat: 23.4884, lon: 89.4192, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 920000,   area: 1059 },
  { id: 53, name: "Jhenaidah",      bn: "ঝিনাইদহ",        division: "Khulna",     lat: 23.5447, lon: 89.1525, coastal: false, river_prone: false, char_land: false, primary_hazard: "Drought",       population: 1720000,  area: 1963 },
  { id: 54, name: "Chuadanga",      bn: "চুয়াডাঙ্গা",      division: "Khulna",     lat: 23.6401, lon: 88.8417, coastal: false, river_prone: false, char_land: false, primary_hazard: "Drought",       population: 1230000,  area: 1156 },
  { id: 55, name: "Meherpur",       bn: "মেহেরপুর",       division: "Khulna",     lat: 23.7621, lon: 88.6318, coastal: false, river_prone: false, char_land: false, primary_hazard: "Drought",       population: 680000,   area: 716  },
  { id: 56, name: "Kushtia",        bn: "কুষ্টিয়া",        division: "Khulna",     lat: 23.9014, lon: 89.1191, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Drought",       population: 2120000,  area: 1608 },
  { id: 57, name: "Barisal",        bn: "বরিশাল",        division: "Barishal",   lat: 22.7010, lon: 90.3535, coastal: true,  river_prone: true,  char_land: true,  primary_hazard: "Cyclone",       population: 2900000,  area: 2784 },
  { id: 58, name: "Bhola",          bn: "ভোলা",          division: "Barishal",   lat: 22.6859, lon: 90.6482, coastal: true,  river_prone: true,  char_land: true,  primary_hazard: "Cyclone",       population: 1980000,  area: 3403 },
  { id: 59, name: "Patuakhali",     bn: "পটুয়াখালী",      division: "Barishal",   lat: 22.3596, lon: 90.3290, coastal: true,  river_prone: true,  char_land: true,  primary_hazard: "Cyclone",       population: 1730000,  area: 3221 },
  { id: 60, name: "Barguna",        bn: "বরগুনা",        division: "Barishal",   lat: 22.1531, lon: 90.1269, coastal: true,  river_prone: true,  char_land: false, primary_hazard: "Cyclone",       population: 960000,   area: 1831 },
  { id: 61, name: "Pirojpur",       bn: "পিরোজপুর",      division: "Barishal",   lat: 22.5795, lon: 89.9759, coastal: true,  river_prone: true,  char_land: false, primary_hazard: "Cyclone",       population: 1180000,  area: 1277 },
  { id: 62, name: "Jhalokati",      bn: "ঝালকাঠি",        division: "Barishal",   lat: 22.6410, lon: 90.1988, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 710000,   area: 716  },
  { id: 63, name: "Tangail",        bn: "টাঙ্গাইল",        division: "Dhaka",      lat: 24.2512, lon: 89.9167, coastal: false, river_prone: true,  char_land: true,  primary_hazard: "River Erosion", population: 4000000,  area: 3414 },
  { id: 64, name: "Narsingdi",      bn: "নরসিংদী",       division: "Dhaka",      lat: 23.9876, lon: 90.7189, coastal: false, river_prone: true,  char_land: false, primary_hazard: "Flood",         population: 2300000,  area: 1141 }
];

export const DISTRICT_COORDS = DISTRICTS.reduce((acc, d) => {
  acc[d.name] = { lat: d.lat, lon: d.lon, bn: d.bn };
  return acc;
}, {});

export const BN_NAMES = DISTRICTS.reduce((acc, d) => {
  acc[d.name] = d.bn;
  return acc;
}, {});

export const getDistrictByName = (name) => DISTRICTS.find(d => d.name === name);
