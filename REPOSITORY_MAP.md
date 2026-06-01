# REPOSITORY_MAP.md
# PAG-X — Complete Repository File Map
> Generated: 2026-06-02 | Analyst: Principal Software Architect

---

## Directory Tree (Annotated)

```
pag-system/                                   ← Project root
│
├── app.py                                    ← [ENTRY POINT] Root launcher
├── requirements.txt                          ← Python package dependencies
├── pag_system.db                             ← Active SQLite database (auto-generated)
├── README.md                                 ← Competition documentation
├── LICENSE                                   ← MIT license
├── PROJECT_UNDERSTANDING.md                  ← Architecture analysis (this session)
├── PROJECT_AUDIT.md                          ← Code audit report (this session)
├── COMPETITION_READINESS_REPORT.md           ← Competition scoring (this session)
├── REPOSITORY_MAP.md                         ← This file
│
├── backend/                                  ← Flask API service layer
│   ├── __init__.py                           ← Python package marker
│   ├── app.py                                ← [CORE] Flask API gateway (517 lines)
│   │
│   ├── services/                             ← Business logic layer
│   │   ├── __init__.py
│   │   ├── risk_engine.py                    ← [CORE] 5-hazard physics scoring engine (98 lines)
│   │   └── gemini_service.py                 ← [CORE] Gemini API + offline fallback (362 lines)
│   │
│   ├── prompts/                              ← AI prompt engineering
│   │   ├── __init__.py
│   │   └── templates.py                      ← [CORE] Gemini system instruction + 13-field prompt (53 lines)
│   │
│   ├── models/                               ← Database layer
│   │   ├── __init__.py
│   │   └── db.py                             ← [CORE] Hybrid PG/SQLite connector + 9-table schema (280+ lines)
│   │
│   ├── demo/                                 ← Competition demo scenarios
│   │   ├── __init__.py
│   │   └── scenarios.py                      ← 7 hardcoded district meteorological presets (78 lines)
│   │
│   └── tests/                                ← [EMPTY] Test directory — no test files exist
│
├── data/                                     ← Real-data engineering layer
│   ├── districts_master.py                   ← [CORE] 64-district Bangladesh registry (108 lines)
│   ├── weather_ingestion.py                  ← OWM + NASA POWER ingestion pipeline (190+ lines)
│   ├── hydrology_ingestion.py                ← BWDB FFWC river level ingestion (130+ lines)
│   ├── gis_ingestion.py                      ← GeoJSON boundary generation script (60+ lines)
│   ├── schema.sql                            ← Full PostgreSQL DDL (9 tables, FK, indexes)
│   │
│   ├── gis/                                  ← GIS boundary files
│   │   ├── bangladesh_districts_simplified.geojson  ← Generated (toy diamond polygons, not real shapes)
│   │   └── boundaries/                       ← [EMPTY] For real GADM/HDX boundaries
│   │
│   ├── weather/                              ← [EMPTY] Weather data storage
│   │   ├── nasa_power/                       ← [EMPTY] For NASA POWER climatology CSVs
│   │   └── openweather/                      ← [EMPTY] For OWM historical JSON
│   │
│   ├── hydrology/                            ← [EMPTY] Hydrology data storage
│   │   └── ffwc/                             ← [EMPTY] For BWDB FFWC gauge readings
│   │
│   ├── disasters/                            ← [EMPTY] Historical disaster records
│   │   └── emdat/                            ← [EMPTY] For EM-DAT Bangladesh subset
│   │
│   ├── population/                           ← [EMPTY] Population data
│   │   └── worldpop/                         ← [EMPTY] For WorldPop gridded data
│   │
│   ├── infrastructure/                       ← [EMPTY] Infrastructure exposure data
│   │   └── osm/                              ← [EMPTY] For OSM cyclone shelters/hospitals
│   │
│   └── cache/                                ← [EMPTY] For cached API responses
│
└── frontend/                                 ← React 18 SPA
    ├── package.json                          ← Node dependencies + dev server proxy
    ├── package-lock.json                     ← Lockfile
    │
    ├── public/                               ← Static HTML shell
    │   └── index.html                        ← [CORE] Tailwind CDN + Leaflet CSS + custom CSS keyframes
    │
    ├── build/                                ← Pre-built production bundle (may be stale)
    │   ├── index.html
    │   └── static/js/main.bd278993.js        ← Compiled bundle
    │
    ├── node_modules/                         ← NPM packages (not tracked by git)
    │
    └── src/                                  ← React source code
        ├── index.js                          ← React DOM mount point
        ├── App.jsx                           ← [CORE] Main SPA shell (393 lines)
        ├── LoginPage.jsx                     ← Glassmorphic auth screen (144 lines)
        │
        ├── SVGMap.jsx                        ← [ORPHANED] v1 SVG map — NOT imported in app
        ├── FullMapView.jsx                   ← [ORPHANED] v1 Leaflet map — NOT imported in app
        ├── LowBandwidthView.jsx              ← [ORPHANED] 2G fallback — NOT imported in app
        │
        └── components/                       ← Active dashboard components
            ├── MapView.jsx                   ← [CORE] Dark Leaflet map with risk pins (163 lines)
            ├── DistrictView.jsx              ← [CORE] SVG gauges + 10-tab AIGC studio (280 lines)
            ├── Simulator.jsx                 ← [CORE] 2035 scenario delta comparison (206 lines)
            ├── SDGImpact.jsx                 ← [CORE] UN SDG radial rings + scores (146 lines)
            └── AlertCenter.jsx               ← [CORE] Bangla TTS + alert log (222 lines)
```

---

## File Relationship Map

### Backend Dependencies

```
app.py (root)
    └─► backend/app.py
            ├─► backend/models/db.py        [init_db(), get_db_connection()]
            ├─► backend/services/risk_engine.py  [calculate_multi_hazards(), generate_risk_reasoning()]
            ├─► backend/services/gemini_service.py  [query_gemini_intelligence()]
            │       └─► backend/prompts/templates.py  [SYSTEM_INSTRUCTION, AIGC_PROMPT_TEMPLATE]
            └─► backend/demo/scenarios.py    [get_demo_scenario()]
```

### Frontend Dependencies

```
public/index.html
    ├─► Tailwind CSS v3 (CDN)
    ├─► Leaflet CSS 1.9.4 (CDN)
    └─► Google Fonts: Inter, JetBrains Mono (CDN)

src/index.js
    └─► src/App.jsx
            ├─► src/LoginPage.jsx
            ├─► src/components/MapView.jsx
            │       └─► window.L (Leaflet, from package.json)
            ├─► src/components/DistrictView.jsx
            ├─► src/components/Simulator.jsx
            ├─► src/components/SDGImpact.jsx
            └─► src/components/AlertCenter.jsx
                    └─► window.speechSynthesis (browser Web Speech API)

NOT CONNECTED (orphaned):
    src/LowBandwidthView.jsx → src/SVGMap.jsx
    src/FullMapView.jsx      (standalone, uses window.L)
```

### Data Layer Dependencies

```
data/weather_ingestion.py
    ├─► data/districts_master.py  [get_all_districts()]
    └─► backend/models/db.py      [get_db_connection()]

data/hydrology_ingestion.py
    ├─► data/districts_master.py  [get_all_districts()]
    └─► backend/models/db.py      [get_db_connection()]

data/gis_ingestion.py
    ├─► data/districts_master.py  [get_all_districts()]
    └─► backend/models/db.py      [get_db_connection()]

data/schema.sql                   (standalone DDL — not imported by Python)
```

### API Endpoint Map

```
POST /api/auth/register    → backend/app.py:register()      → db.py (INSERT users)
POST /api/auth/login       → backend/app.py:login()         → db.py (SELECT users) + PyJWT
POST /api/risk/assess      → backend/app.py:assess_risk()   → risk_engine + gemini_service + db.py
GET  /api/risk/history     → backend/app.py:get_history()   → db.py (SELECT risk_assessments)
GET  /api/alerts           → backend/app.py:get_alerts()    → db.py (SELECT alerts_log)
POST /api/demo/trigger     → backend/app.py:trigger_demo()  → scenarios + risk_engine + gemini_service + db.py
```

### Database Table Map (pag_system.db / PostgreSQL)

```
users
    ← Created by: db.py:init_db()
    ← Written by: backend/app.py:register() + init_db() seed
    ← Read by:    backend/app.py:login()

districts
    ← Created by: db.py:init_db()
    ← Written by: data/weather_ingestion.py (district sync)
    ← Read by:    data/hydrology_ingestion.py, data/gis_ingestion.py
    → FK parent to: weather_data, river_data, disaster_history,
                    population_data, infrastructure_data

weather_data
    ← Created by: db.py:init_db()
    ← Written by: data/weather_ingestion.py
    → FK → districts.id

river_data
    ← Created by: db.py:init_db()
    ← Written by: data/hydrology_ingestion.py
    → FK → districts.id

disaster_history
    ← Created by: db.py:init_db()
    ← Not yet written by any script

population_data
    ← Created by: db.py:init_db()
    ← Not yet written by any script

infrastructure_data
    ← Created by: db.py:init_db()
    ← Not yet written by any script

risk_assessments                               ← PRIMARY TABLE
    ← Created by: db.py:init_db()
    ← Written by: backend/app.py:assess_risk() + trigger_demo()
    ← Read by:    backend/app.py:get_history()

alerts_log
    ← Created by: db.py:init_db()
    ← Written by: backend/app.py (when risk_level in [High, Critical])
    ← Read by:    backend/app.py:get_alerts()
```

---

## File-by-File Purpose Table

| File | Lines | Active? | Purpose |
|------|-------|---------|---------|
| `app.py` | 14 | ✅ | Root launcher |
| `requirements.txt` | 6 | ✅ | Python dependencies |
| `pag_system.db` | — | ✅ | SQLite database (binary) |
| `README.md` | 331 | ✅ | Project documentation |
| `LICENSE` | ~20 | ✅ | MIT license |
| `backend/__init__.py` | 0 | ✅ | Package marker |
| `backend/app.py` | 517 | ✅ | Flask API gateway — 6 routes, auth, cache, rate limit |
| `backend/services/__init__.py` | 0 | ✅ | Package marker |
| `backend/services/risk_engine.py` | 98 | ✅ | 5-hazard physics scoring + reasoning |
| `backend/services/gemini_service.py` | 362 | ✅ | Gemini API + full offline fallback |
| `backend/prompts/__init__.py` | 0 | ✅ | Package marker |
| `backend/prompts/templates.py` | 53 | ✅ | Gemini prompt templates |
| `backend/models/__init__.py` | 0 | ✅ | Package marker |
| `backend/models/db.py` | 280+ | ✅ | Hybrid PG/SQLite connector + 9-table schema |
| `backend/demo/__init__.py` | 0 | ✅ | Package marker |
| `backend/demo/scenarios.py` | 78 | ✅ | 7 hardcoded competition demo profiles |
| `backend/tests/` | — | ⚠️ | Empty directory — no test files |
| `data/districts_master.py` | 108 | ✅ | 64-district Bangladesh registry |
| `data/weather_ingestion.py` | 190+ | ✅ | OWM + NASA POWER + seasonal fallback |
| `data/hydrology_ingestion.py` | 130+ | ✅ | BWDB FFWC station-based river monitoring |
| `data/gis_ingestion.py` | 60+ | ✅ | GeoJSON polygon generator |
| `data/schema.sql` | 120+ | ✅ | PostgreSQL DDL (not auto-run) |
| `data/gis/bangladesh_districts_simplified.geojson` | — | ⚠️ | Toy geometry — diamond bounding boxes |
| `data/gis/boundaries/` | — | ❌ | Empty — real GADM data not fetched |
| `data/weather/nasa_power/` | — | ❌ | Empty — no CSVs stored |
| `data/weather/openweather/` | — | ❌ | Empty — no JSONs stored |
| `data/hydrology/ffwc/` | — | ❌ | Empty — no gauge readings stored |
| `data/disasters/emdat/` | — | ❌ | Empty — no EM-DAT data |
| `data/population/worldpop/` | — | ❌ | Empty — no WorldPop data |
| `data/infrastructure/osm/` | — | ❌ | Empty — no OSM data |
| `data/cache/` | — | ❌ | Empty — no cached responses |
| `frontend/package.json` | 24 | ✅ | React deps + CRA proxy config |
| `frontend/public/index.html` | 100 | ✅ | HTML shell + Tailwind CDN + custom CSS |
| `frontend/src/index.js` | ~10 | ✅ | React DOM mount |
| `frontend/src/App.jsx` | 393 | ✅ | Main SPA: nav, state, demo bar, page routing |
| `frontend/src/LoginPage.jsx` | 144 | ✅ | Glassmorphic login screen |
| `frontend/src/SVGMap.jsx` | 54 | ❌ | **Orphaned** v1 SVG map (not imported) |
| `frontend/src/FullMapView.jsx` | 57 | ❌ | **Orphaned** v1 Leaflet map (not imported) |
| `frontend/src/LowBandwidthView.jsx` | 55 | ❌ | **Orphaned** 2G fallback view (not imported) |
| `frontend/src/components/MapView.jsx` | 163 | ✅ | Leaflet dark map with 15 district pins |
| `frontend/src/components/DistrictView.jsx` | 280 | ✅ | Gauge rings + override form + AIGC studio |
| `frontend/src/components/Simulator.jsx` | 206 | ✅ | 2035 scenario delta bars + KPI cards |
| `frontend/src/components/SDGImpact.jsx` | 146 | ✅ | SDG radial rings + summary card |
| `frontend/src/components/AlertCenter.jsx` | 222 | ✅ | Bangla TTS + sound wave + alert log |
| `frontend/build/` | — | ⚠️ | Stale production build (may be outdated) |

---

## Known Bugs Catalog

| # | File | Line(s) | Bug | Impact |
|---|------|---------|-----|--------|
| 1 | `DistrictView.jsx` | 166 | `"{districtData.reasoning}"` renders as literal string | Reasoning text hidden from judges |
| 2 | `App.jsx` | 12-19 | Mymensingh missing from DEMO_DISTRICTS array | 7th backend preset inaccessible from UI |
| 3 | `MapView.jsx` | 4-20 | Only 15/64 districts in DISTRICT_COORDS | 49 districts invisible on map |
| 4 | `DistrictView.jsx` | 4-8 | BN_NAMES only maps 12 districts | 52 districts show English name only |
| 5 | `weather_ingestion.py` | ~120 | Districts without prior DB sync are silently skipped | Partial data on first run |
| 6 | `data/gis/...geojson` | — | Diamond polygon geometry — not real boundaries | GeoJSON overlay would look wrong |
