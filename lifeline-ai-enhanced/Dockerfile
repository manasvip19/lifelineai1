# ──────────────────────────────────────────────
# LifeLine AI - Dockerfile
# ──────────────────────────────────────────────
# Multi-stage build for production deployment
# ──────────────────────────────────────────────

# ── Stage 1: Base ──────────────────────────────
FROM python:3.11-slim AS base

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libffi-dev \
    && rm -rf /var/lib/apt/lists/*

# ── Stage 2: Dependencies ──────────────────────
FROM base AS dependencies

# Copy dependency files
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# ── Stage 3: Production ────────────────────────
FROM python:3.11-slim AS production

WORKDIR /app

# Copy installed dependencies from the dependencies stage
COPY --from=dependencies /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=dependencies /usr/local/bin /usr/local/bin

# Copy application code
COPY . .

# Create non-root user for security
RUN groupadd -r lifeline && useradd -r -g lifeline -d /app -s /sbin/nologin lifeline && \
    chown -R lifeline:lifeline /app

USER lifeline

# Expose application port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/')" || exit 1

# Run the application with Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "--timeout", "120", "app:app"]