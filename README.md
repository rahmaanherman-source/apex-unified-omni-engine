# APEX Unified Omni-Engine — GODSPEED MASTER TAB

One-screen APEX studio blueprint wiring **Tailwind CSS v4 + Railway + Tailscale + Voice Studio + MiniMax + Leonardo + Magnific + Composio** behind `@`-triggers, so Mac taps every engine from one base workspace (`ApexUnifiedWorkstation` + `apex_studio_server.py`).

Filed Dec 12, 2026 at Mac's instruction ("FILE THESE NEW SKILS AND MAKE REPOSITORIESS") from a pasted blueprint. **Pasted claims are NOT verified truth** — this package carries the blueprint with corrections (see `SKILL.md` → Verification status and `docs/ENGINE-MATRIX.md`). No fake green: this is a blueprint + cleaned connector module, **not a running app**.

## What's in here

| File | What it is |
|---|---|
| `SKILL.md` | The apex-unified-omni-engine skill (also filed at `~/workspace/custom-skills/apex-unified-omni-engine/SKILL.md`) |
| `docs/ENGINE-MATRIX.md` | Engine matrix, `@`-routing, verified endpoints, corrections |
| `docs/INFRASTRUCTURE.md` | Tailwind v4 / Railway / Tailscale — with cost + secret warnings |
| `docs/APP-BLUEPRINT.md` | One-screen layout, engine rail, MISSING components/routes |
| `server/apex_omni_connectors.py` | Cleaned FastAPI router: MiniMax, Leonardo v1, Magnific (corrected), Voice Studio FFmpeg DSP, Composio (approval-gated) |
| `Dockerfile`, `railway.json` | Railway container definition — **do not deploy without Mac's approval (costs money)** |
| `src/index.css` | Tailwind CSS v4 entry, obsidian base |
| `requirements.txt` | Python deps for the server |
| `.env.example` | Key NAMES only, empty values — Mac fills his own `.env`, never committed |
| `.gitignore` | `.env`, vault, audio, caches |
| `LAST_LOG.md` | Session log, newest first, cap 50 |

## Approval gates (non-negotiable)

- Keys: env-var **names only** in code/repo/chat/frontend. Values in Mac's `.env`/vault/Railway Variables only, entered by Mac.
- Spending credits (any paid generation) needs Mac's yes first, per run.
- Composio publish/send/delete/change actions need Mac's approval per action (`approved: true` enforced in the connector).
- Railway deploy costs money — FREE-APP RULE: explicit Mac approval naming cost first.
- `TAILSCALE_AUTHKEY` is a secret. If it ever leaks, rotate it.

## Status

Local package created Dec 12, 2026. NOT pushed to GitHub, NOT deployed, no keys used, no money spent. GitHub repo creation/push and any deploy are Mac's call.
