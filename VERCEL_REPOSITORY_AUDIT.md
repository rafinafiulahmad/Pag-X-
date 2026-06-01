# PAG-X Climate Intelligence Platform
## Vercel Pre-Deployment Repository Audit (Phase 1)

**Date:** June 2, 2026  
**Auditor:** Antigravity (QA & Systems Architect)  
**Audit Target:** PAG-X Monorepo Layout  
**Verdict:** ✅ PASSED

---

## 1. Repository Structure & Workspace Layout

PAG-X is structured as a decoupled monorepo, cleanly dividing the client frontend from the backend microservice:

```
pag-system/                 <-- Root Workspace
├── backend/                <-- Flask API microservice
│   ├── app.py              <-- Primary API runner
│   ├── auth.py             <-- Security auth modules
│   ├── real_risk_engine.py <-- Multi-hazard scoring math
│   └── data/               <-- SQLite databases & EM-DAT records
├── frontend/               <-- React SPA client (Vercel target)
│   ├── package.json        <-- NPM scripts & dependencies
│   ├── vercel.json         <-- Vercel deployment overrides
│   ├── public/             <-- Static index.html & manifest assets
│   └── src/                <-- React UI components
├── vercel.json             <-- Global workspace Vercel routing
├── Dockerfile              <-- Backend Docker instructions
├── docker-compose.yml      <-- Local orchestration services
└── requirements.txt        <-- Python backend packages
```

---

## 2. Dependencies & Build Framework Audits

### A. Frontend: `frontend/package.json`
*   **Framework**: Create React App (`react-scripts` v5.0.1).
*   **React Runtime**: React v18.2.0 (Dual compatibility with React Leaflet canvas layers).
*   **Core Dependencies**:
    *   `react`, `react-dom` (v18.2.0)
    *   `leaflet` (v1.9.4) — lightweight canvas map rendering
    *   `react-leaflet` (v4.2.1) — React components for Leaflet
    *   `axios` (v1.4.0) — API networking clients
*   **Build Scripts**:
    *   `npm run build`: Executes optimized Webpack code-splitting production builds.
*   **Analysis**: No bloated graphing dependencies or unnecessary UI modules, enabling an exceptionally fast loading baseline.

---

## 3. Pre-Deployment Configuration Audits

### A. Root `vercel.json` & `frontend/vercel.json`
*   **Clean URLs**: Enabled (`"cleanUrls": true`) for secure, clean index navigation.
*   **Framework Preset**: Specified explicitly as `"create-react-app"`.
*   **Routing Rules**: Both manifests use advanced rewrites to prevent browser-refresh `404` deep linking crashes on edge networks.
*   **Cache Injections**: Aggressive static caching headers configured for `/static/*` assets (`max-age=31536000`).

---

## 4. Portability & High-Availability Configurations

*   **Dockerfile & docker-compose.yml**: Multi-stage Python container runner using Gunicorn (`bind 0.0.0.0:5001`), fully decoupled from the React build folder.
*   **Security Lock**: Verified `FLASK_DEBUG=false` lock, completely blocking developmental stack trace leakage to the public internet.
