# Multi-stage production-ready Dockerfile
FROM python:3.11-slim AS base


# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=8000

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY . /app/

# Create a non-root user and assign permissions
RUN useradd -m -s /bin/bash appuser && \
    chown -R appuser:appuser /app

USER appuser

# Collect static files and perform initial migrations
RUN python manage.py collectstatic --noinput || true

EXPOSE 8000

# Healthcheck to verify application readiness
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/')" || exit 1

# Default command using Gunicorn production WSGI server
CMD ["gunicorn", "Online_Medical_Facility.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
