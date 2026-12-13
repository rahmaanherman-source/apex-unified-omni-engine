# APEX Unified Omni-Engine — Railway container (blueprint, Dec 12, 2026)
# WARNING: Railway costs money. Do NOT deploy without Mac's explicit
# approval naming the cost (FREE-APP RULE). Secrets (API keys,
# TAILSCALE_AUTHKEY) go in Railway Variables only — never in this file/repo.
FROM python:3.11-slim

# FFmpeg for Voice Studio DSP; curl/ca-certificates + Tailscale for mesh.
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg curl ca-certificates && \
    curl -fsSL https://tailscale.com/install.sh | sh && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Start Tailscale daemon only if TAILSCALE_AUTHKEY is set (secret, env only),
# then launch FastAPI on Railway's PORT.
# NOTE: apex_studio_server.py is MISSING (blueprint) — build it before deploy.
CMD sh -c 'if [ -n "$TAILSCALE_AUTHKEY" ]; then tailscaled --tun=userspace-networking & sleep 2 && tailscale up --authkey=$TAILSCALE_AUTHKEY --hostname=apex-studio-railway; fi && uvicorn apex_studio_server:app --host 0.0.0.0 --port ${PORT:-8000}'
