# Infrastructure — Tailwind v4 + Railway + Tailscale

Blueprint from Mac's pasted GODSPEED MASTER TAB (Dec 12, 2026), filed with warnings. **Nothing here is deployed.** No GitHub push, no Railway deploy, no spend without Mac's explicit word.

## Tailwind CSS v4
- Entry: `src/index.css` with `@import "tailwindcss";`, compiled via Vite.
- Base: obsidian `#07070B` background, white text, APEX look locked (gold accents, electric mint/blue sparingly, quiet luxury). Upgrade function, never look.

## Railway — ⚠️ COSTS MONEY
- Purpose (blueprint): always-on cloud container for `apex_studio_server.py` so the studio works anywhere, not only when Mac's machine is open.
- Files in this package: `Dockerfile` (Python 3.11 + FFmpeg + Tailscale), `railway.json` (DOCKERFILE builder, restart ON_FAILURE, max 5 retries).
- **FREE-APP RULE:** Railway is a paid service. No deploy, no plan upgrade, no usage spend without Mac's explicit yes naming the cost first.
- Paste claims (persistent `/vault` volume, GPU/CPU workers, auto-deploy from GitHub): UNVERIFIED — confirm plan/volume behavior before relying on them. A container filesystem is not a vault; anything that must survive redeploys needs a real volume or external storage, decided with Mac.
- Secrets go in Railway **Variables** (entered by Mac): `MINIMAX_API_KEY`, `LEONARDO_API_KEY`, `MAGNIFIC_API_KEY`, `COMPOSIO_API_KEY`, `GOOGLE_API_KEY`, `TAILSCALE_AUTHKEY`. Never in the repo, Dockerfile, or chat.

## Tailscale — ⚠️ AUTHKEY IS A SECRET
- Purpose (blueprint): zero-trust encrypted mesh linking Mac's machines + the Railway container over private MagicDNS (`100.x.y.z`), zero open public ports.
- `TAILSCALE_AUTHKEY` is a credential. Env var only (Railway Variables / local `.env`). Never in chat, code, repo, or screenshots. If it ever appears anywhere it shouldn't, Mac rotates it in the Tailscale admin console.
- Dockerfile starts `tailscaled` in userspace-networking mode only if `TAILSCALE_AUTHKEY` is set, hostname `apex-studio-railway`.
- **Device claims in the paste are UNVERIFIED — MISSING, confirm with Mac:** specific iPhone model, "2010 iMac 24/7 radio server" (`imac-radio`), Windows 11 PC as studio host. Known from Mac's record: Dell 27" all-in-one (Windows) is his build machine (GPU/RAM/SSD unknown); Tailscale was NOT connected on Muse's VM (checked Dec 9, 2026); the Dell is not paired to Muse, so Muse cannot reach it directly.
- Hostnames in the paste (`apex-studio.tailnet-name.ts.net`, `apex-studio-railway:8000`, `imac-radio:8000`) are placeholders until Mac's real tailnet names exist.

## Local-first default
Until Mac approves Railway cost: run `apex_studio_server.py` locally on Mac's machine, frontend pointed at localhost. Tailscale (free tier) can still mesh Mac's own devices once he signs in on each — his taps, his accounts.
