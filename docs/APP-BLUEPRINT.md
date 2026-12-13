# App Blueprint — One-Screen APEX Omni Studio

From the pasted `App.tsx` (Dec 12, 2026). **Blueprint, not a running app** — missing pieces are listed MISSING below and must be built (or cut by Mac's word) before anything is called done. APEX look locked: obsidian `#07070B` / `#0C0C12` rails, gold `#f59e0b`-family accents, cyan for voice/live, quiet luxury. When Mac supplies reference pictures, the exact-picture-build skill governs the UI build.

## Layout (one screen)
- **Left one-tap engine rail** (w-20/24): APEX badge + one button per engine — icon, label, `@tag`; active engine highlighted in its color.
- **Top header:** "APEX OMNI STUDIO" title; compute-node switcher (LOCAL / TAILSCALE / RAILWAY); 🔑 API & MCP Vault toggle; one-tap social launchpad buttons (open popup windows back to the workstation).
- **Vault panel (toggle):** Tailscale mesh URL, active key NAMES (never values), radio bridge URL.
- **Voice Studio section:** pitch (semitones) input + Apply Studio Vocal DSP; 4-stem splitter + live hold-to-record mic punch-in; clickable Whisper lyric word pills; target window `[start s – end s]` + replacement-word input + "Clone & Splice Word ($0)"; master audio player.
- **Universal `@`-command composer:** engine tag chips, "Powered by …" line, prompt textarea prefilled with the active engine's template, status log, Launch button.

## Engine rail (blueprint templates)
`@voice` Voice Studio · `@lyria` Lyria Beat · `@minimax` MiniMax 3.0 · `@veo` Veo Camera · `@leonardo` Leonardo AI · `@magnific` Magnific 10K · `@stitch` Stitch UI · `@composio` Composio · `@arena` AI Arena. Each carries a starter prompt template (e.g. `@lyria 92 BPM, F minor…`). Template claims (model versions, "44.1 kHz", "10,056px", "2,000+ apps") are paste claims — corrected figures live in `docs/ENGINE-MATRIX.md`; templates get fixed when built.

## MISSING — must build or cut (no fake green)
- [ ] `apex_studio_server.py` main FastAPI app (connectors router exists; app shell does not)
- [ ] `src/components/StemSplitterAndMicPunchIn.tsx` — imported by paste, does not exist
- [ ] `src/components/ClickableWordMap.tsx` — imported by paste, does not exist
- [ ] `POST /api/studio/word-surgery` — called by paste, no route
- [ ] Stem-split + Whisper word-map backend routes — no routes
- [ ] `@lyria`, `@veo`, `@stitch`, `@arena` backend routes — composer buttons with nothing behind them (dead controls until built)
- [ ] Magnific task-polling route (upscaler is async `task_id`)
- [ ] Mac's real social account links (paste has generic homepages)
- [ ] Device confirmation: iPhone model / iMac radio server / Windows host (UNVERIFIED)
- [ ] Vite/React/Tailwind project scaffold (`package.json`, `src/main.tsx`, etc.) — only `src/index.css` filed
- [ ] Vault static serving (`/vault/...`) + auth on every route before any non-local exposure

## Build order (when Mac says build)
1. Confirm devices + which engines Mac has accounts/keys for (names only).
2. Backend shell + connectors; prove each route with one real, Mac-approved run; log evidence in `LAST_LOG.md`.
3. Missing components/routes above — build or cut by Mac's word.
4. Frontend one screen; screenshot-compare vs Mac's reference pictures.
5. Railway/Tailscale only after Mac approves cost + enters secrets himself.
