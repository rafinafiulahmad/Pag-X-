# PROJECT_AUDIT.md
# PAG-X — Full System Audit Report
> Generated: 2026-06-02 | Analyst: Principal Software Architect + Technical Reviewer

---

## 1. Strengths

### Architecture
- ✅ **Clean Unified Gateway**: Single Flask API file handles all routing, auth, caching, and logging — no microservice sprawl.
- ✅ **Offline-First Intelligence**: The `generate_local_fallback()` engine produces genuinely rich, structured 13-field AIGC content without *any* external API key. This makes the demo completely bulletproof for competition environments.
- ✅ **Hybrid Database Router**: `db.py` attempts PostgreSQL first and transparently falls back to SQLite. The `SafePostgresCursor` wrapper correctly translates `?` → `%s` placeholders. Zero code changes needed to switch databases.
- ✅ **Physics-Based Risk Engine**: All 5 hazard formulas use real agrometeorology logic (saturation thresholds, evaporation triggers, hydraulic shear proxies). Scores are explainable, bounded, and deterministic.
- ✅ **SHA-256 Input Caching**: Response caching by input hash prevents redundant Gemini calls on repeated queries for the same parameters.
- ✅ **Full Input Validation**: Strict range checks on all 6 meteorological parameters with helpful error messages.

### Frontend
- ✅ **Premium Dark UI**: Glassmorphism, animated SVG gauges, Leaflet dark tiles, glowing pulse animations, Inter + JetBrains Mono typography — genuinely impressive visual quality.
- ✅ **Bangla TTS**: Web Speech API reads native Bengali alerts aloud with sound wave animation. Rare and powerful for competition demos.
- ✅ **10-Tab AIGC Studio**: Copy-to-clipboard for all 13 output types. Judges can immediately use image/video prompts.
- ✅ **Competition Demo Bar**: One-click scenario loading without login tokens — critical for smooth judged presentations.
- ✅ **Responsive Layout**: Tailwind 12-column grid collapses appropriately at mobile/tablet breakpoints.
- ✅ **Session Persistence**: JWT + user stored in `localStorage`; page refresh preserves login state.

### Data Engineering
- ✅ **64-District Registry**: Complete BBS 2022 demographics, lat/lon centroids, hazard exposure profiles, and OWM city IDs for all districts.
- ✅ **Ingestion Scripts**: `weather_ingestion.py`, `hydrology_ingestion.py`, `gis_ingestion.py` created and verified to run successfully.
- ✅ **Full SQL Schema**: `schema.sql` defines 9 production-ready PostgreSQL tables with FK constraints, computed columns, and performance indexes.

---

## 2. Weaknesses

### Critical Weaknesses
- 🔴 **Test Suite Is Empty**: `backend/tests/` directory exists, README promises `test_api.py`, but the file does not exist. Zero automated tests in the codebase.
- 🔴 **Demo Endpoint Has No Authentication**: `POST /api/demo/trigger` runs the full risk + Gemini pipeline with no JWT requirement. Any unauthenticated caller can trigger unlimited Gemini API calls, consuming quota.
- 🔴 **Hardcoded Admin Credentials in UI**: `LoginPage.jsx` hardcodes `{ username: 'admin', password: 'Admin@1234' }` as default form values. This is acceptable for competition demo but is a critical security issue for any real deployment.
- 🔴 **Map Shows Only 15 Districts**: `MapView.jsx` `DISTRICT_COORDS` only defines 15 districts (and `DistrictView.jsx` `BN_NAMES` only maps 12), while the system has data for all 64 districts. Most districts are invisible on the map.

### Significant Weaknesses
- 🟠 **Three Orphaned Legacy Components**: `SVGMap.jsx`, `FullMapView.jsx`, and `LowBandwidthView.jsx` are not imported anywhere in the current app. They represent a previous version (v1/v2) and add confusion. They use a white/light theme and Bengali-only text — visually incompatible with the current dark dashboard.
- 🟠 **`FullMapView.jsx` Uses Stale File Header**: The comment reads `// dashboard/src/FullMapView.jsx` — an artifact of a previous directory structure that was never cleaned up.
- 🟠 **Data Directories Are All Empty**: `data/weather/`, `data/hydrology/`, `data/disasters/`, `data/population/`, `data/infrastructure/` are empty scaffolding folders. No actual CSV or JSON data files have been committed.
- 🟠 **GIS GeoJSON Is Toy Geometry**: `bangladesh_districts_simplified.geojson` uses diamond-shaped 4-point bounding polygons (hash-based), not real administrative boundaries. The map cannot display actual district shapes.
- 🟠 **`DistrictView.jsx` Reasoning Bug**: Line 166 renders `"{districtData.reasoning}"` as a JSX literal string with quotes — the curly braces expression is inside a string literal, so it displays the literal text `"{districtData.reasoning}"` rather than the actual value.
- 🟠 **`App.jsx` Demo District List Mismatch**: The front-end demo bar has `Mymensingh` labeled as `"River Erosion"` but the button array only lists 6 districts (missing Mymensingh). `backend/demo/scenarios.py` has 7 presets including Mymensingh. The 7th preset is accessible via API but not exposed in the demo bar UI.

### Minor Weaknesses
- 🟡 **In-Memory Rate Limiter**: Resets on process restart; not distributed. A multi-worker deployment (gunicorn -w 4) would have independent per-worker rate limit counters.
- 🟡 **In-Memory Cache**: `assessment_cache` dict resets on restart. All cached assessments are lost if the server restarts.
- 🟡 **SQLite Concurrent Writes**: SQLite will serialize all writes. Under load, the `assess` endpoint will queue. Fine for demo, problematic for production.
- 🟡 **Stale Build Directory**: `frontend/build/` exists from a prior build. May be served by Flask's static file serving accidentally if configured.
- 🟡 **No `.env.example` File**: README references `cp .env.example .env` but `.env.example` does not exist in the repository.
- 🟡 **No Dockerfile**: README mentions Docker deployment but no `Dockerfile` or `docker-compose.yml` exists.
- 🟡 **`weather_ingestion.py` Missing `districts` Table Sync**: The weather ingestion script calls `SELECT id FROM districts WHERE name = ?` but the `districts` table is only populated if `init_db()` + the ingestion script's own INSERT block runs first. The INSERT logic is present but the table-existence check uses a `SELECT` that silently skips if the district isn't in the table yet, relying on prior seeding.

---

## 3. Technical Debt

| Item | Severity | Location | Description |
|------|----------|----------|-------------|
| No tests | 🔴 Critical | `backend/tests/` | Zero test coverage across all 517 lines of backend logic |
| Orphaned v1 components | 🟠 High | `src/SVGMap.jsx`, `src/FullMapView.jsx`, `src/LowBandwidthView.jsx` | Three files unused by current app, different design system |
| JSX string literal bug | 🟠 High | `DistrictView.jsx:166` | `"{districtData.reasoning}"` renders as literal string |
| Demo bar incomplete | 🟠 High | `App.jsx:12-19` | Mymensingh preset missing from UI despite existing in backend |
| Map coordinate gap | 🟠 High | `MapView.jsx:4-20` | Only 15/64 districts visible on map |
| Empty data directories | 🟠 High | `data/weather/` etc. | No actual data committed; ingestion scripts exist but aren't automated |
| Missing `.env.example` | 🟡 Medium | Repository root | README instructs `cp .env.example .env` but file doesn't exist |
| Missing Dockerfile | 🟡 Medium | Repository root | Deployment docs reference Docker but no config present |
| Hard-coded credentials | 🟡 Medium | `LoginPage.jsx:13` | Admin credentials pre-filled in form defaults |
| Demo endpoint no auth | 🟡 Medium | `backend/app.py:401` | `/api/demo/trigger` bypasses JWT entirely |
| Stale build | 🟡 Low | `frontend/build/` | May be from a different source version |
| OWM city IDs mostly 0 | 🟡 Low | `districts_master.py` | 59/64 districts have `owm_city_id: 0`, falling back to lat/lon |

---

## 4. Scalability Issues

| Component | Current Limit | Bottleneck |
|-----------|--------------|------------|
| Database | SQLite (single writer) | Will serialize all writes; no concurrent write capacity |
| Rate limiter | In-memory dict | Not shared across workers/processes |
| Cache | In-memory dict | Not persistent; no TTL; unbounded growth possible |
| Gemini calls | Synchronous `requests.post()` | Blocks Flask worker thread for 3-8 seconds |
| Map districts | 15 hardcoded coords | Cannot scale to all 64 without code changes |
| Demo scenarios | 7 hardcoded presets | Adding districts requires editing `scenarios.py` |
| Session storage | `localStorage` JWT | Cannot be invalidated server-side without blocklist |

**Recommended scaling path:**
1. Replace in-memory cache/rate-limiter → Redis
2. Replace sync Gemini calls → Celery/async queue
3. Replace SQLite → PostgreSQL (schema already exists)
4. Replace hardcoded map coords → dynamic from `districts_master.py` or GeoJSON

---

## 5. Security Issues

| Issue | Severity | Details |
|-------|----------|---------|
| Hard-coded credentials in source | 🔴 High | `Admin@1234` in `LoginPage.jsx` and seeded in `db.py` |
| Demo endpoint unauthenticated | 🔴 High | `/api/demo/trigger` triggers Gemini calls without auth |
| JWT secret default value | 🟠 Medium | Default `"pagx-super-secure-key-2026-dynamic-token"` in code; must be overridden via env var |
| CORS wildcard `*` | 🟠 Medium | All origins allowed in dev; must be restricted in production |
| No HTTPS enforcement | 🟡 Low | HTTP only; sensitive auth tokens can be intercepted without TLS |
| Token not invalidatable | 🟡 Low | No server-side token blocklist; logout only clears localStorage |
| SQLite injection risk | 🟡 Low | Parameterized queries used correctly; risk is low but SQLite has no row-level security |

---

## 6. Performance Issues

| Issue | Impact | Location |
|-------|--------|---------|
| Synchronous Gemini API call | 3-8s latency per new assessment | `gemini_service.py:44` — `requests.post(..., timeout=12)` |
| Map re-renders on every state update | Leaflet `clearLayers()` + re-render all pins on any data change | `MapView.jsx:60-135` |
| Tailwind loaded via CDN | ~30ms extra per page load | `public/index.html:16` |
| Leaflet loaded via CDN (CSS) + npm (JS) | Dual loading path | `public/index.html:66` + `package.json` |
| History API fetches up to 50 rows | Could return large JSON payloads | `backend/app.py:335` |
| No pagination on history/alerts | All 50/30 records returned always | Endpoints lack `?limit=` or `?page=` parameters |

---

## 7. Fake / Demo Logic

| Feature | Status | Evidence |
|---------|--------|---------|
| 7 demo meteorological scenarios | **Demo-only** | `backend/demo/scenarios.py` — static hardcoded values |
| 12 DEFAULT_DISTRICTS with hardcoded scores | **Demo-only** | `App.jsx:29-42` — hardcoded risk_level and overall_score |
| Local fallback AIGC generator | **Demo but high quality** | `gemini_service.py:57-361` — rich but deterministic per hazard type |
| SDG scores via multiplier formula | **Approximation** | `sdg_mapping` calculated as `overall_score × constant` |
| Scenario A/B economic values | **Generated estimates** | Calculated as `score × constant` — not from real economic models |
| 2035 futures simulation | **AI-generated, not modeled** | Gemini/fallback generates plausible values, not climate model output |
| Population displacement forecasts | **Rough estimates** | `score × 450` (flood), `score × 600` (cyclone), etc. |
| River hydrology readings | **Seasonal estimation** | `hydrology_ingestion.py` generates values based on month/district hash |
| Weather readings | **Seasonal fallback** | `weather_ingestion.py` generates climate-plausible values without OWM key |

---

## 8. Missing Functionality

| Feature | Status | Priority |
|---------|--------|---------|
| Test suite (`test_api.py`) | ❌ Missing | High |
| `.env.example` file | ❌ Missing | High |
| Real weather API integration (requires key) | ⚠️ Partial | High |
| Real river level API (FFWC live feed) | ⚠️ Stubbed | High |
| All 64 districts on the map | ❌ Only 15 | High |
| GeoJSON real district boundaries | ❌ Toy geometry | Medium |
| Real EM-DAT historical disaster data | ❌ Empty dir | Medium |
| Real WorldPop population density data | ❌ Empty dir | Medium |
| Real OSM infrastructure/shelters data | ❌ Empty dir | Medium |
| Dockerfile / docker-compose | ❌ Missing | Medium |
| Role-based permissions (DDM vs Viewer) | ⚠️ Role stored but not enforced | Medium |
| LowBandwidthView integration | ❌ Orphaned | Low |
| Pagination on history/alerts endpoints | ❌ Missing | Low |
| Automated data ingestion scheduler (cron) | ❌ Missing | Low |
| Redis cache/rate-limiter | ❌ Missing | Low |
| Multi-hazard simultaneous display | ⚠️ Shows primary only | Low |
