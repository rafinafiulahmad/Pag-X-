# PROJECT_UNDERSTANDING.md
# PAG-X — Complete System Architecture & Understanding
> Generated: 2026-06-02 | Analyst: Principal Software Architect + Climate AI Researcher

---

## 1. Project Purpose

**PAG-X** (Predictive Anticipatory Governance for Climate Resilience) is a national-scale AI climate intelligence platform purpose-built for Bangladesh. Its core mission is to shift government disaster management from *reactive* (arriving after damage) to *anticipatory* (acting 48–96 hours before peak impact).

The platform combines:
- **Physics-informed multi-hazard risk scoring** (5 concurrent climate threats)
- **Google Gemini AI** for generating 13 categories of actionable governance content
- **Interactive digital twin map** of Bangladesh with live risk overlays
- **Real-time alert dispatch** with Bangla TTS voice synthesis
- **UN SDG alignment engine** scoring impact across 5 global goals
- **2035 Future Scenario Simulator** comparing action vs. inaction outcomes

Built as a competition entry for the **AIGC for Future Global Challenge 2026**.

---

## 2. System Architecture

```
┌────────────────────────────────────────────────────────────────────────────┐
│                           PAG-X FULL PIPELINE                              │
├────────────────┬──────────────────────┬─────────────────┬──────────────────┤
│  DATA SOURCES  │    RISK ENGINE       │  GEMINI AI      │   REACT DASHBOARD│
│                │                      │                 │                  │
│ • OWM API Key  │  calculate_multi_    │  13-output AIGC │  MapView.jsx     │
│   (optional)   │  hazards():          │  JSON payload:  │  DistrictView.jsx│
│ • NASA POWER   │  - Flood (0-100)     │  - narrative    │  Simulator.jsx   │
│   Agro API     │  - Cyclone (0-100)   │  - alert        │  SDGImpact.jsx   │
│ • BWDB FFWC    │  - Drought (0-100)   │  - bangla       │  AlertCenter.jsx │
│   (scraped)    │  - Heatwave (0-100)  │  - ngo_plan     │  AigcStudio      │
│ • Demo         │  - Erosion (0-100)   │  - gov_plan     │                  │
│   Scenarios    │                      │  - sitrep       │  Tailwind CSS v3 │
│   (7 presets)  │  generate_risk_      │  - img_prompt   │  Leaflet.js 1.9  │
│                │  reasoning():        │  - vid_prompt   │  Inter + JBMono  │
│                │  - primary hazard    │  - social       │  CDN fonts       │
│                │  - overall_score     │  - press        │                  │
│                │  - risk_level        │  - scenario_a   │                  │
│                │  - reasoning text    │  - scenario_b   │                  │
│                │                      │  - sdg_mapping  │                  │
├────────────────┴──────────────────────┴─────────────────┴──────────────────┤
│                         PERSISTENCE & API LAYER                            │
│  Flask REST API (port 5001) + SQLite DB (fallback → PostgreSQL configured) │
│  JWT Auth (24hr) · In-memory Rate Limiter (60/min) · SHA-256 Cache        │
└────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Folder-by-Folder Explanation

### `/` — Root
| File | Purpose |
|------|---------|
| `app.py` | Root launcher — injects `backend/` into sys.path, calls `init_db()`, starts Flask on port 5001 |
| `requirements.txt` | Python deps: Flask 3.0.3, PyJWT 2.8.0, bcrypt 4.1.3, requests 2.32.3, psycopg2-binary 2.9.9 |
| `pag_system.db` | Active SQLite database with 9 tables seeded by `init_db()` |
| `README.md` | Full project documentation for competition judges |
| `LICENSE` | MIT license |

### `/backend/` — Flask API Gateway
| File | Purpose |
|------|---------|
| `app.py` | Core API file (517 lines). Defines 6 routes, rate limiter, JWT decorator, CORS middleware, SHA-256 cache. |
| `__init__.py` | Package marker |

### `/backend/services/` — Intelligence Layer
| File | Purpose |
|------|---------|
| `risk_engine.py` | 98 lines. Pure-Python physics equations for 5 hazard scores + explainable reasoning generator |
| `gemini_service.py` | 362 lines. REST call to Gemini 1.5 Flash in JSON mode; **full offline fallback** for all 5 hazard types returning 13-field structured dict |

### `/backend/prompts/` — AI Prompt Engineering
| File | Purpose |
|------|---------|
| `templates.py` | 53 lines. `SYSTEM_INSTRUCTION` (JSON-mode enforcer) + `AIGC_PROMPT_TEMPLATE` (13-field structured request) |

### `/backend/models/` — Database Layer
| File | Purpose |
|------|---------|
| `db.py` | Hybrid DB connector — attempts PostgreSQL first (env vars), falls back to SQLite. Creates 9 tables on `init_db()`. SHA-256 compatible `?` placeholder translation via `SafePostgresCursor`. |

### `/backend/demo/` — Competition Demo Engine
| File | Purpose |
|------|---------|
| `scenarios.py` | 78 lines. Hardcoded meteorological profiles for 7 districts: Kurigram (Flood), Sylhet (Flood), Sunamganj (Flood), Cox's Bazar (Cyclone), Dhaka (Heatwave), Mymensingh (River Erosion), Rajshahi (Drought) |

### `/backend/tests/` — Test Suite
| Status | Contents |
|--------|---------|
| ⚠️ EMPTY | Directory exists, `test_api.py` mentioned in README but **file does not exist** |

### `/data/` — Real-Data Engineering Layer
| File | Purpose |
|------|---------|
| `districts_master.py` | Master registry: all 64 Bangladesh districts with lat/lon, division, population (BBS 2022), area, hazard profile, OWM city IDs |
| `weather_ingestion.py` | OWM + NASA POWER pipeline for all 64 districts; physics-grounded seasonal fallback |
| `hydrology_ingestion.py` | BWDB FFWC river level ingestion; station-based danger level monitoring |
| `gis_ingestion.py` | Generates simplified GeoJSON polygon boundaries for Leaflet overlay |
| `schema.sql` | Full PostgreSQL DDL: 9 tables with FK constraints, performance indexes, and computed columns |
| `gis/bangladesh_districts_simplified.geojson` | 64 simplified diamond-polygon district boundaries (generated) |
| `weather/`, `hydrology/`, `gis/`, `population/`, `disasters/`, `infrastructure/` | **Empty directories** — data scaffold awaiting real ingestion |

### `/frontend/` — React 18 SPA
| File | Purpose |
|------|---------|
| `package.json` | React 18.2, react-scripts 5.0.1, Leaflet 1.9.4, Axios 1.4.0; proxy → localhost:5001 |
| `public/index.html` | HTML shell; injects **Tailwind v3 CDN**, Leaflet CSS, Google Fonts (Inter + JetBrains Mono), custom CSS keyframes |
| `src/index.js` | React DOM root mount |
| `src/App.jsx` | 393-line main SPA: 5-page nav, demo bar, global state, API calls, loading overlay |
| `src/LoginPage.jsx` | Glassmorphic login form; pre-filled `admin / Admin@1234`; role info display |

### `/frontend/src/components/` — Dashboard Panels
| Component | Lines | Purpose |
|-----------|-------|---------|
| `MapView.jsx` | 163 | Dark Leaflet map; 15 hardcoded district coords; colored risk rings; flyTo animation; dual legend |
| `DistrictView.jsx` | 280 | SVG gauge rings for 5 hazards; override form; 10-tab AIGC studio with copy |
| `Simulator.jsx` | 206 | Side-by-side 2035 scenario delta bars; 4 KPI cards; 5 metric comparisons |
| `SDGImpact.jsx` | 146 | Radial progress rings for SDGs 1,3,9,11,13; overall score; summary card |
| `AlertCenter.jsx` | 222 | Bangla TTS (Web Speech API); sound wave viz; NGO/Gov action lists; alert log |

### `/frontend/src/` — Legacy/Orphan Components
| File | Status | Notes |
|------|--------|-------|
| `SVGMap.jsx` | ⚠️ **Orphaned** | Old v1 SVG map with hardcoded Bengali static data; not imported anywhere in current app |
| `FullMapView.jsx` | ⚠️ **Orphaned** | Old Leaflet map with light theme + 6 hardcoded districts; not imported anywhere |
| `LowBandwidthView.jsx` | ⚠️ **Orphaned** | 2G fallback view importing SVGMap; not imported anywhere in current app |

### `/frontend/build/` — Production Build
Pre-compiled static assets from a previous `npm run build`. May be stale vs. source.

---

## 4. Data Flow Diagram

```
USER ACTION (Login / Demo Click / Manual Override)
         │
         ▼
React App.jsx (state: activeData, mapDistricts, loading)
         │
         ├─── POST /api/demo/trigger  ──────────────────────────────────────┐
         │                                                                   │
         └─── POST /api/risk/assess (JWT required)                          │
                      │                                                     │
                      ▼                                                     │
         backend/app.py route handler                                       │
              │                                                             │
              ├─ 1. Validate JWT + rate limit                               │
              │                                                             │
              ├─ 2. SHA-256 cache lookup                                    │
              │      └─ HIT → return cached JSON immediately               │
              │                                                             │
              ├─ 3. Risk Engine (on cache miss)                             │
              │      backend/services/risk_engine.py                       │
              │      └─ 5 physics formulas → {Flood, Cyclone, Drought,     │
              │         Heatwave, River Erosion} scores                    │
              │         + primary_hazard + reasoning text                  │
              │                                                             │
              ├─ 4. Gemini Intelligence Layer                               │
              │      backend/services/gemini_service.py                    │
              │      ├─ GEMINI_API_KEY set → POST to Gemini 1.5 Flash API  │
              │      │   responseMimeType: application/json                │
              │      └─ Key missing / timeout → generate_local_fallback()  │
              │         (3600-char rich structured Python dict)             │
              │                                                             │
              ├─ 5. Persist to SQLite/PostgreSQL                           │
              │      risk_assessments table (29 columns)                   │
              │      alerts_log table (if High/Critical)                   │
              │                                                             │
              └─ 6. Return JSON payload ◄────────────────────────────────┘
                      {region, primary_disaster, overall_score,
                       risk_level, 5 hazard scores, reasoning, inputs,
                       aigc: {13 fields}}
         │
         ▼
React state update → MapView, DistrictView, Simulator, SDGImpact, AlertCenter
```

---

## 5. API Flow Diagram

```
CLIENT                     FLASK GATEWAY                    SERVICES
  │                              │                               │
  ├── POST /api/auth/login ─────►│                               │
  │                              ├─ bcrypt.checkpw()             │
  │◄── {token, user} ───────────┤ ├─ jwt.encode()               │
  │                              │                               │
  ├── POST /api/risk/assess ────►│                               │
  │   Authorization: Bearer ...  ├─ jwt.decode()                 │
  │                              ├─ check_rate_limit(ip)         │
  │                              ├─ get_cache_key() → SHA-256    │
  │                              ├─ cache miss →─────────────────►calculate_multi_hazards()
  │                              │                               │  returns 5 scores
  │                              │◄──────────────────────────────┤
  │                              ├─────────────────────────────► generate_risk_reasoning()
  │                              │◄──────────────────────────────┤
  │                              ├─────────────────────────────► query_gemini_intelligence()
  │                              │                               │  → Gemini API or fallback
  │                              │◄──────────────────────────────┤
  │                              ├─ INSERT risk_assessments      │
  │                              ├─ INSERT alerts_log (if high)  │
  │◄── full JSON payload ───────┤                               │
  │                              │                               │
  ├── POST /api/demo/trigger ───►│                               │
  │   {district: "Kurigram"}     ├─ get_demo_scenario()          │
  │                              ├─ same pipeline as above ──────►
  │◄── full JSON payload ───────┤                               │
  │                              │                               │
  ├── GET /api/risk/history ────►│                               │
  │◄── [{50 latest records}] ───┤ SELECT * ORDER BY DESC LIMIT 50
  │                              │                               │
  ├── GET /api/alerts ──────────►│                               │
  │◄── [{30 latest alerts}] ────┤ SELECT * ORDER BY DESC LIMIT 30
```

---

## 6. Frontend Flow

```
Browser Load
    │
    ▼
index.html → Tailwind CDN + Leaflet CSS loaded
    │
    ▼
index.js → ReactDOM.render(<App/>)
    │
    ▼
App.jsx → check localStorage for pagx_token + pagx_user
    │
    ├─ NOT found → render <LoginPage onLogin={setUser}/>
    │       │
    │       └─ POST /api/auth/login
    │          Store token + user → setUser()
    │
    └─ FOUND → render main dashboard
         │
         ├─ useEffect → refreshMapData() → GET /api/risk/history
         │   Merges history with DEFAULT_DISTRICTS for map pins
         │
         ├─ HEADER: nav tabs [Map, Simulator, SDG, Alerts, AIGC]
         │
         ├─ MAIN CONTENT (switches on `page` state):
         │   ├─ 'map'       → <MapView/> + <DistrictView/>
         │   ├─ 'simulator' → <Simulator/>
         │   ├─ 'sdg'       → <SDGImpact/>
         │   ├─ 'alerts'    → <AlertCenter/>
         │   └─ 'aigc'      → <AigcStudio/> (defined inline in App.jsx)
         │
         └─ FOOTER: Competition Demo Bar
             6 district buttons → runDemo(name)
             → POST /api/demo/trigger → setActiveData()
```

---

## 7. Backend Flow

```
app.py (root)
    │
    ├─ init_db() → backend/models/db.py
    │   ├─ Attempt PostgreSQL (env: POSTGRES_*)
    │   └─ Fallback: SQLite pag_system.db
    │   Creates 9 tables: users, districts, weather_data, river_data,
    │   disaster_history, population_data, infrastructure_data,
    │   risk_assessments, alerts_log
    │   Seeds admin user (bcrypt hash)
    │
    └─ Flask app.run(port=5001)
        │
        ├─ @before_request: CORS preflight + rate limiting
        ├─ @after_request: inject CORS headers
        ├─ @errorhandler: structured JSON 500s
        │
        └─ Routes:
            POST /api/auth/register  → create user
            POST /api/auth/login     → verify + JWT
            POST /api/risk/assess    → @token_required + full pipeline
            GET  /api/risk/history   → last 50 assessments
            GET  /api/alerts         → last 30 alerts
            POST /api/demo/trigger   → no auth, same pipeline as assess
```

---

## 8. AI Workflow

```
query_gemini_intelligence(region, hazard, score, level, weather_inputs, reasoning)
    │
    ├─ GEMINI_API_KEY present?
    │   YES:
    │   ├─ Format AIGC_PROMPT_TEMPLATE (13-field structured request)
    │   ├─ Add SYSTEM_INSTRUCTION (JSON-mode enforcement)
    │   ├─ POST to: generativelanguage.googleapis.com/v1beta/models/
    │   │           gemini-1.5-flash:generateContent
    │   ├─ generationConfig: {responseMimeType: "application/json", temperature: 0.2}
    │   ├─ Parse candidates[0].content.parts[0].text → json.loads()
    │   └─ Return 13-field dict
    │
    └─ NO KEY / TIMEOUT / ERROR:
        generate_local_fallback(region, hazard, ...)
        ├─ if hazard == "Flood"    → flood-specific narrative + Bangla + plans
        ├─ elif hazard == "Cyclone" → cyclone-specific content
        ├─ elif hazard == "Drought" → drought-specific content
        ├─ elif hazard == "Heatwave" → heatwave-specific content
        └─ else (River Erosion)    → erosion-specific content
        
        + Common SDG mapping (SDGs 1,3,9,11,13 with score formulas)
        
        Returns identical 13-field dict structure (API-compatible)
```

---

## 9. Risk Engine Workflow

```
calculate_multi_hazards(rainfall_mm, temperature_c, wind_speed_kmh,
                        river_level_m, soil_moisture, historical_records)
    │
    ├─ Input clipping (prevent overflow):
    │   rainfall: [0, 1000], temp: [-10, 60], wind: [0, 400]
    │   river: [0, 30], moisture: [0, 100], hist: [0, 10]
    │
    ├─ FLOOD:
    │   base = (rainfall/350 × 45) + (river/14 × 45) + (moisture/100 × 10)
    │   score = (base × 0.85) + (hist/10 × 15)  → clamp [0,100]
    │
    ├─ CYCLONE:
    │   base = (wind/260 × 75) + (rainfall/300 × 25)
    │   score = (base × 0.85) + (hist/10 × 15)  → clamp [0,100]
    │
    ├─ DROUGHT:
    │   moisture_deficit = 100 - moisture
    │   rainfall_deficit = 100 - (rainfall/35 × 100)
    │   temp_factor = max(temp-25, 0) / 20
    │   base = (deficit × 0.5) + (rain_def × 0.3) + (temp_f × 20)
    │   score = (base × 0.80) + (hist/10 × 20)  → clamp [0,100]
    │
    ├─ HEATWAVE:
    │   if temp ≥ 35: base = 50 + ((temp-35)/13 × 40) + ((100-moist)/100 × 10)
    │   else:         base = (max(temp-15,0)/20 × 40)
    │   score = (base × 0.90) + (hist/10 × 10)  → clamp [0,100]
    │
    └─ RIVER EROSION:
        base = (river/12 × 60) + (rainfall/350 × 40)
        score = (base × 0.80) + (hist/10 × 20)  → clamp [0,100]
    
    Returns: {"Flood": f, "Cyclone": c, "Drought": d, "Heatwave": h, "River Erosion": e}

generate_risk_reasoning(region, hazards, ...)
    ├─ max_hazard = argmax(hazards)
    ├─ max_score  = hazards[max_hazard]
    ├─ level = get_risk_level(score):  ≥75→Critical, ≥50→High, ≥25→Moderate, ≥10→Low, else→Safe
    └─ Templates a human-readable scientific reasoning sentence per hazard type
```

---

## 10. SDG Workflow

```
SDGImpact.jsx receives districtData (from App state)
    │
    ├─ aigc.sdg_mapping → array of 5 SDG objects from Gemini or fallback
    │   Each: { sdg_number, impact_score (0-100), description }
    │
    ├─ SDG_META lookup → {title, emoji, official UN color, desc}
    │
    ├─ Renders per SDG:
    │   ├─ Colored number badge (official SDG color)
    │   ├─ RadialProgress SVG ring (stroke-dashoffset animation)
    │   ├─ Progress bar
    │   └─ Description text
    │
    └─ Summary card:
        ├─ avgScore = mean of 5 impact_scores
        └─ Mini score list with SDG colors

Fallback SDG mapping (local engine):
    SDG1:  score = overall_score × 0.95
    SDG3:  score = overall_score × 0.85
    SDG9:  score = overall_score × 0.90
    SDG11: score = overall_score × 0.88
    SDG13: score = overall_score × 0.98
```
