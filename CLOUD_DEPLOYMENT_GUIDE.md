# PAG-X Bangladesh Climate Intelligence Platform
## Cloud Deployment Guide (Phase 4)

This guide documents the procedures for achieving high-performance cloud hosting of PAG-X. The platform is designed with a **decoupled Jamstack architecture**:
*   **Frontend**: Deployed to global edge networks (Vercel or Netlify) as a secure Single Page Application (SPA).
*   **Backend & DB**: Deployed to containerized cloud runners (Railway or Render) utilizing SQLite or PostgreSQL.

---

## 1. Frontend Cloud Deployment Options

### Option A: Vercel (Recommended)
Vercel is the primary recommended platform for hosting the React frontend due to its first-class edge caching and routing capabilities.

#### 1. Setup Configuration (`vercel.json`)
PAG-X has been shipped with an optimized root and frontend `vercel.json` to handle SPA clean URLs and routing:
```json
{
  "version": 2,
  "cleanUrls": true,
  "framework": "create-react-app",
  "rewrites": [
    {
      "source": "/api/:path*",
      "destination": "https://your-backend-url.railway.app/api/:path*"
    },
    {
      "source": "/((?!api|static|assets|favicon.ico|manifest.json).*).*",
      "destination": "/index.html"
    }
  ]
}
```

#### 2. Import & Deploy
1. Push the repository to GitHub, GitLab, or Bitbucket.
2. Log into the Vercel Dashboard and click **Add New ➔ Project**.
3. Import the repository.
4. If deploying from a monorepo, set the **Root Directory** as `frontend`.
5. Set the Framework Preset as **Create React App**.
6. Set the **Build Command** as `npm run build` and **Output Directory** as `build`.
7. Configure Environment Variables (see Section 3).
8. Click **Deploy**.

---

### Option B: Netlify
Netlify provides parallel capabilities with custom redirect rules for React SPA routing.

#### 1. Setup Configuration (`_redirects`)
To support React Router refreshes on Netlify, we configure a custom `_redirects` file in the build folder:
```text
/*    /index.html   200
/api/*  https://your-backend-url.railway.app/api/:splat  200
```
This is auto-generated inside `frontend/public/_redirects` or can be added to the Netlify configuration panel.

#### 2. Deploy Steps
1. In the Netlify Dashboard, click **Add new site ➔ Import an existing project**.
2. Connect your Git provider and select the repository.
3. If monorepo, set **Base directory** to `frontend`.
4. Set **Build command** to `npm run build`.
5. Set **Publish directory** to `frontend/build`.
6. Add Environment Variables (see Section 3).
7. Click **Deploy Site**.

---

## 2. Backend Cloud Deployment Options

### Option A: Railway (Recommended)
Railway is ideal for the Flask API due to its native support for persistent volumes, Dockerfiles, and zero-downtime restarts.

#### 1. Zero-Config Deployment
PAG-X is pre-packaged with a production `Dockerfile` in the root:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV FLASK_APP=backend.app
ENV FLASK_DEBUG=false
EXPOSE 5001
CMD ["gunicorn", "--bind", "0.0.0.0:5001", "--workers", "4", "backend.app:app"]
```

#### 2. Deploy Steps
1. Log into Railway and select **New Project ➔ Deploy from GitHub**.
2. Choose the PAG-X repository.
3. Railway automatically detects the root `Dockerfile` and schedules a container build.
4. Add the required backend variables in the **Variables** tab (see Section 3).
5. Railway exposes a public URL (e.g., `https://pagx-backend.up.railway.app`). Update this in the frontend Vercel rewrite configuration.

---

### Option B: Render
Render is an excellent alternative that supports free-tier containerized web services.

#### 1. Deploy Steps
1. In the Render Dashboard, click **New ➔ Web Service**.
2. Connect your repository.
3. Choose the **Runtime** as `Docker` (Render will build the root `Dockerfile` automatically).
4. Set the **Instance Type** (e.g., Free).
5. Under **Advanced**, add Environment Variables (see Section 3).
6. Click **Create Web Service**. Render will build and launch Gunicorn.

---

## 3. Environment Variables Specification

Ensure the following key-value pairs are configured in the dashboard consoles:

### Frontend Variables (Vercel / Netlify)
| Key | Value | Description |
| :--- | :--- | :--- |
| `REACT_APP_API_URL` | `https://your-backend-url.railway.app` | Base URL of the deployed Flask backend API (optional if rewrites are active) |

### Backend Variables (Railway / Render)
| Key | Value | Description | Security Requirement |
| :--- | :--- | :--- | :--- |
| `FLASK_ENV` | `production` | Deactivates development warnings | Highly Recommended |
| `FLASK_DEBUG` | `false` | Completely suppresses traceback leaks (SEC-07) | **Critical Hardening** |
| `JWT_SECRET` | `your-random-32-character-secret` | High-entropy key for token generation (SEC-01) | **Required** |
| `DATABASE_URL` | `postgresql://user:pass@host:port/db` | Production database connection string | Optional (Falls back to SQLite) |
| `WEATHER_API_KEY` | `your-live-weatherapi-key` | Triggers high-fidelity live telemetry updates | Optional (Falls back to physics models) |
| `GEMINI_API_KEY` | `your-google-gemini-key` | Triggers dynamic AIGC warning generation | Optional (Falls back to offline templates) |

---

## 4. Production Database Configurations

### A. Fallback Setup: SQLite (Persistent Disk)
By default, the backend initializes a local database at `backend/pagx_hybrid.db`.
*   **On Railway/Render**: Standard containers are ephemeral (wiped on restart). If using SQLite in production, you must attach a **Persistent Volume Mount** at `/app/backend` (mount path `/app/backend/pagx_hybrid.db`) to ensure user profiles and disaster history are preserved between deployments.

### B. Standard Setup: PostgreSQL (Managed Database)
For large-scale production, provision a PostgreSQL database on Railway or Render.
1. Copy the Database Connection String.
2. Paste it as `DATABASE_URL` in the backend environment variables.
3. The Flask app will automatically detect the Postgres prefix, run `init_db()` to construct tables, and seed the default 64 districts at first launch.
4. Import the EM-DAT disaster records by running the seeder script in the terminal:
   ```bash
   python3 -m backend.data.disaster_history.import_disasters
   ```

---

## 5. Verification Checklist

1.  **CORS Validation**: Test that the frontend is permitted to execute requests by verifying the `Access-Control-Allow-Origin` header maps securely to the Vercel domain.
2.  **SPA Routing**: Click deep links (e.g., `/alerts`) and refresh the browser. The page must render successfully without returning a Vercel/Netlify `404 Not Found` error.
3.  **Weather Feed**: Request `GET /api/weather?district=Kurigram` and verify the `_meta` field contains live telemetry timestamps or fallback signatures.
