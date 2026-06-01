# DEPLOYMENT_GUIDE.md
# PAG-X Deployment Guide

This guide describes how to deploy the PAG-X platform in production or staging environments. PAG-X is a containerized, full-stack application composed of:
1. **Frontend**: React Single Page Application (SPA) served via Nginx.
2. **Backend**: Flask API server running under Gunicorn.
3. **Database**: SQLite (default for simplicity) or PostgreSQL (recommended for production multi-worker configurations).

---

## 📋 Prerequisites

Ensure the deployment host has the following installed:
- [Docker](https://docs.docker.com/get-docker/) (v20.10.0 or higher)
- [Docker Compose](https://docs.docker.com/compose/install/) (v2.0.0 or higher)

---

## 🚀 Quick Start (Local or Staging Build)

### 1. Clone & Set Up Directory
Navigate to the root directory containing the project:
```bash
cd /home/devil/Desktop/pag-system
```

### 2. Configure Environment Variables
Copy the template environment file:
```bash
cp .env.example .env
```
Generate a secure, random key for `JWT_SECRET`:
```bash
python3 -c "import secrets; print('JWT_SECRET=' + secrets.token_hex(32))" >> .env
```
Edit `.env` to add your external API credentials:
```bash
# Required for live Weather updates (Free tier API key from weatherapi.com)
WEATHER_API_KEY=your_weatherapi_key_here

# Required for Live Gemini AI Advisory and Scenarios
GEMINI_API_KEY=your_gemini_key_here
```

### 3. Build and Start Container Services
Run the following command to start both the React frontend and Flask backend in the background:
```bash
docker compose up -d --build
```

### 4. Seed the Database
Seed the historical disaster records (EM-DAT CRED floods, cyclones, droughts, and heatwaves) into the database:
```bash
docker compose exec backend python3 -m backend.data.disaster_history.import_disasters
```

### 5. Access the Platform
Once started, open your web browser and navigate to:
- **Frontend**: [http://localhost:3000](http://localhost:3000)
- **Backend API**: [http://localhost:5001](http://localhost:5001)

Default login credentials:
- **Username**: `admin`
- **Password**: `Admin@1234`

---

## 🛠️ Configuration Options

### Using PostgreSQL (Production Database)
To swap the SQLite database for a resilient PostgreSQL instance:
1. In `docker-compose.yml`, uncomment the `db` service block and the `pagx_postgres` volume block.
2. Edit `.env` to include your PostgreSQL credentials:
   ```env
   POSTGRES_HOST=db
   POSTGRES_PORT=5432
   POSTGRES_DB=pag_system
   POSTGRES_USER=pag_admin
   POSTGRES_PASSWORD=your_secure_password
   ```
3. Restart the services:
   ```bash
   docker compose down
   docker compose up -d --build
   ```

### Gunicorn Worker Customization
The backend container runs under Gunicorn with 4 workers. For heavier concurrent loads:
Adjust the worker count inside the `Dockerfile` `CMD` block:
```dockerfile
--workers 8
```

---

## 🔍 Diagnostics & Health Checks

### Check Container Status
Verify all services are up and healthy:
```bash
docker compose ps
```

### Live Log Streaming
View real-time application logs to diagnose ingestion or AI generation issues:
```bash
docker compose logs -f
```

### Reset In-Memory Cache
The backend weather cache refreshes automatically every 15 minutes. To force-clear all cached data, restart the backend service:
```bash
docker compose restart backend
```
