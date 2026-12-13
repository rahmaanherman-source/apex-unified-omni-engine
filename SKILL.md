---
name: apex-unified-omni-engine
description: "APEX Unified Omni-Engine / GODSPEED MASTER TAB blueprint (filed Dec 12, 2026 from Mac's pasted blueprint, with verified corrections): one-screen APEX studio wiring Tailwind CSS v4 + Railway + Tailscale + Voice Studio + MiniMax + Leonardo + Magnific + Composio behind @-triggers. Triggers: '@voice', '@minimax', '@leonardo', '@magnific', '@composio', '@lyria', '@veo', '@stitch', '@arena', 'omni-engine', 'Godspeed master tab', 'ApexUnifiedWorkstation', 'apex_studio_server', 'apex_omni_connectors', wiring a generation engine into the APEX studio."
---

# APEX Unified Omni-Engine — GODSPEED MASTER TAB

Filed Dec 12, 2026 at Mac's instruction ("FILE THESE NEW SKILS AND MAKE REPOSITORIESS") from a pasted blueprint. **Pasted claims are NOT verified truth.** This skill carries the blueprint *with corrections* (see Verification status). No fake green: nothing here is a running app until built and proven with real gates.

Repo package: `~/workspace/repos/apex-unified-omni-engine/` (docs, cleaned `server/apex_omni_connectors.py`, Dockerfile, railway.json, Tailwind v4 `src/index.css`, `.env.example` names-only). Local only until Mac says otherwise — no GitHub push, no Railway deploy, no spend without his word.

## The idea (blueprint)

One base workspace (`ApexUnifiedWorkstation` frontend + `apex_studio_server.py` FastAPI backend) so Mac taps every engine from one screen: left one-tap engine rail, `@`-command composer, Voice Studio panel, compute-node selector (local / Tailscale / Railway), API & MCP vault panel, one-tap social launchpad. APEX look never changes: obsidian/navy-black, gold accents, electric mint/blue sparingly, quiet luxury. Upgrade function, never look.

## Engine matrix & routing

| Trigger | Engine | Role in the studio | Route (blueprint) |
|---|---|---|---|
| `@voice` | Voice Studio | Vocal booth: voice-clone profile vault, pitch/formant, de-esser, harmonizer, $0 local word punch-in/surgery | `POST /api/studio/connectors/voice-studio-dsp` (local FFmpeg DSP) |
| `@lyria` | Google Lyria | Beat/instrumental generation | MISSING — no route in blueprint |
| `@minimax` | MiniMax Music + voice clone | Music generation, cover preprocess, cloned-voice TTS | `POST /api/studio/connectors/minimax` |
| `@veo` | Google Veo | Video generation w/ native audio | MISSING — no route in blueprint |
| `@leonardo` | Leonardo.Ai | Image/motion assets, Elements consistency, bg removal | `POST /api/studio/connectors/leonardo` |
| `@magnific` | Magnific AI | Creative upscaler, relight, image-to-video enhance; MCP server | `POST /api/studio/connectors/magnific` |
| `@stitch` | Google Stitch | UI screen generation w/ DESIGN.md tokens | MISSING — no route in blueprint |
| `@composio` | Composio | Universal bridge to connected apps (Gmail, Drive, Shopify, Slack, Notion, YouTube, schedulers…) via MCP/SDK | `POST /api/studio/connectors/composio` |
| `@arena` | APEX Arena | Multi-model head-to-head compare | MISSING — no route in blueprint |

Routing law: the `@tag` selects the engine; the composer text (tag stripped) is the prompt; the compute-node selector chooses where the backend runs (local machine / Tailscale peer / Railway container) — it never changes the look or the prompt. Status log reports the real response; errors surface plainly, never swallowed into fake success.

## Infrastructure (blueprint)

- **Tailwind CSS v4** — `@import "tailwindcss";` in `src/index.css`, compiled via Vite. Obsidian base `#07070B`, white text.
- **Railway** — always-on cloud container for `apex_studio_server.py` (Dockerfile: Python 3.11 + FFmpeg + Tailscale; `railway.json` DOCKERFILE builder, restart ON_FAILURE). **Railway costs money** — Mac's FREE-APP RULE applies: no deploy, no plan, no spend without Mac's explicit yes naming the cost. Persistent volume / GPU claims in the paste are UNVERIFIED.
- **Tailscale** — zero-trust mesh linking Mac's machines + Railway over private MagicDNS, zero open public ports. **`TAILSCALE_AUTHKEY` is a secret** — env var only, never in chat, code, repo, or frontend. Device claims in the paste (specific iPhone model, "2010 iMac 24/7 radio server", Windows 11 PC as studio host) are **UNVERIFIED — MISSING, confirm with Mac** before writing them anywhere as fact. Known from Mac's record: a Dell 27" all-in-one (Windows) is his build machine; Tailscale was NOT connected on Muse's VM (checked Dec 9, 2026); the Dell is not paired to Muse.

## Voice Studio DSP (blueprint, local $0 chain)

FFmpeg chain in the connectors module: pitch shift (`asetrate`/`aresample`/`atempo` by semitones) → highpass 75 Hz → warm EQ (220 Hz, +warmth dB) + presence (4.2 kHz) → compressor (−16 dB, 4:1) → optional stereo doubler (`aecho`) → 44.1 kHz 24-bit WAV in the vault. Filenames are path-traversal-guarded (basename only, must resolve inside the vault). Word surgery / stem splitter / clickable Whisper word map are blueprint UI — components and routes MISSING (below).

## Approval gates (non-negotiable)

1. **Keys: env-var NAMES only.** `MINIMAX_API_KEY`, `LEONARDO_API_KEY`, `MAGNIFIC_API_KEY`, `COMPOSIO_API_KEY`, `GOOGLE_API_KEY`, `TAILSCALE_AUTHKEY` — values live in Mac's `.env`/vault/Railway Variables only. Never values in chat, code, repo, screenshots, or frontend bundle. Mac enters keys himself.
2. **Spending credits needs Mac's yes first** — every paid generation (MiniMax, Leonardo, Magnific, Veo, Lyria) is a spend. Show what it costs / which account before running; one yes = that run.
3. **Composio actions that publish/send/delete/change external accounts need Mac's approval per action** — the connector enforces an explicit `approved: true` flag in the request; no flag, no execution. Read-only search/list still gets reported plainly.
4. **Railway deploy = spending money** — explicit Mac approval naming cost before any deploy (FREE-APP RULE).
5. **Tailscale authkey is a secret** — treat like a password; if it ever appears in chat/logs/repo, tell Mac to rotate it.
6. **No fake green.** DONE only with real evidence: server starts, route returns real response, output file exists and plays/opens. Demo labeled DEMO. Missing pieces marked MISSING, never invented.

## Verification status (checked Dec 12, 2026 — corrections to the paste)

- **MiniMax:** `POST https://api.minimax.io/v1/music_generation` with model `music-3.0` — VERIFIED in official docs Dec 12, 2026. Cover flow = `music-cover` model + `POST /v1/music_cover_preprocess` (extracts structured lyrics/timestamps for edit + re-render); the paste's `refer_audio_url` field is **NOT verified** — do not ship it as fact. Docs note paid API availability changing Aug 2026 — **recheck before relying** on any MiniMax endpoint/model.
- **Leonardo:** Phoenix 1.0 modelId `de7d3faf-762f-48e0-b3b7-9d0ac3a3fcf3` on `POST https://cloud.leonardo.ai/api/rest/v1/generations` — VERIFIED. Newer models live on `/api/rest/v2/generations` with a *different payload* (model string, not modelId) — **never mix v1/v2 payloads**; the paste's "API (v2)" label with a v1 payload is exactly that mix-up. Model roster claims in the paste (Flux/Nano Banana/Seedream/Hailuo/Veo via Leonardo) are UNVERIFIED.
- **Magnific:** paste's endpoint/header are **WRONG**. Correct: `POST https://api.magnific.com/v1/ai/image-upscaler` with **`x-magnific-api-key`** header; async — returns `task_id`, poll for result. MCP server at `https://mcp.magnific.com` (OAuth). "10K / 10,056px" claim UNVERIFIED.
- **Composio:** docs say **1,500+ apps** (paste's "2,000+" is inflated). Sessions are the recommended pattern; direct `tools.execute` requires a toolkit **version** — the cleaned connector takes an explicit version param. "Composio Instant / wallet" claims UNVERIFIED.
- **Devices:** iPhone model, 2010 iMac radio server, Windows PC host — UNVERIFIED, MISSING, confirm with Mac.
- **App.tsx in the paste is a blueprint, not a running app.** It imports missing components `StemSplitterAndMicPunchIn` and `ClickableWordMap`, and calls missing backend routes (`/api/studio/word-surgery`, stem-split, word-map, iMac radio queue; `@lyria/@veo/@stitch/@arena` have no routes at all). Build order: backend routes + components first, then wire UI, then prove with real runs.
- **Social launchpad URLs** in the paste are generic homepages (Snapchat/Instagram/TikTok/YouTube/X) — placeholders for Mac's real account links, MISSING until he supplies them.

## Build order (when Mac says build)

1. Confirm devices + which engines he actually has accounts/keys for (names only).
2. Backend: `apex_studio_server.py` + connectors router; prove each route with one real, Mac-approved run; log evidence.
3. Missing components/routes (stem splitter, word map, word surgery) — build or cut by Mac's word.
4. Frontend one screen, APEX look locked; screenshot-compare against Mac's reference pictures (exact-picture-build skill governs).
5. Railway/Tailscale only after Mac approves cost + supplies authkey into Railway Variables himself.
6. `LAST_LOG.md` at repo root, newest first, cap 50 — updated every session.
