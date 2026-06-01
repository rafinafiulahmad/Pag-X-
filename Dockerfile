# ── PAG-X Backend Dockerfile ──────────────────────────────────────────────────
# Builds the Flask API server with all dependencies.
# Frontend is served separately (see docker-compose.yml).

FROM python:3.11-slim

# Metadata
LABEL maintainer="PAG-X Climate Intelligence Platform"
LABEL description="PAG-X Backend — Predictive Anticipatory Governance for Bangladesh"
LABEL version="2.0"

# Prevent Python from writing .pyc files and buffering stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Install system dependencies (needed for psycopg2-binary)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies first (layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir gunicorn==21.2.0

# Copy application source
COPY . .

# Expose backend port
EXPOSE 5001

# Health check — verifies the API is responding
HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
    CMD python3 -c "import urllib.request; urllib.request.urlopen('http://localhost:5001/api/alerts')" || exit 1

# Initialise database on startup, then serve with Gunicorn
# Use 4 sync workers — sufficient for demo; increase for production load
CMD ["sh", "-c", "python3 app.py --init-only 2>/dev/null || python3 -c 'import sys; sys.path.insert(0, \".\"); from backend.models.db import init_db; init_db(); print(\"DB initialised.\")' && gunicorn --bind 0.0.0.0:5001 --workers 4 --timeout 60 --log-level info 'app:app'"]
