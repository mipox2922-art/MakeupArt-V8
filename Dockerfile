FROM python:3.12-slim

# ===========================
# Environment
# ===========================
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app

# ===========================
# Working Directory
# ===========================
WORKDIR /app

# ===========================
# System Dependencies
# ===========================
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        gcc \
        libpq-dev && \
    rm -rf /var/lib/apt/lists/*

# ===========================
# Python Dependencies
# ===========================
COPY requirements.txt .

RUN python -m pip install --upgrade pip && \
    python -m pip install --no-cache-dir -r requirements.txt

# ===========================
# Application
# ===========================
COPY . .

# ===========================
# Network
# ===========================
EXPOSE 8000

# ===========================
# Health Check
# ===========================
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')" || exit 1

# ===========================
# Start Application
# ===========================
CMD [
    "uvicorn",
    "app.main:app",
    "--host",
    "0.0.0.0",
    "--port",
    "8000"
]
