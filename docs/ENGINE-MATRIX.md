# Engine Matrix & Routing

One screen, `@`-trigger routing. The tag selects the engine; composer text (tag stripped) is the prompt; compute-node selector (local / Tailscale / Railway) chooses where the backend runs — never changes look or prompt. Status log reports the real response; errors surface plainly.

| Trigger | Engine | Role | Backend route | Key (name only) | Status |
|---|---|---|---|---|---|
| `@voice` | Voice Studio | Vocal booth: clone profile vault, pitch/formant, de-esser, harmonizer, $0 local word punch-in | `POST /api/studio/connectors/voice-studio-dsp` | — (local FFmpeg) | DSP route in connectors; word surgery MISSING |
| `@lyria` | Google Lyria | Beat/instrumental generation | — | `GOOGLE_API_KEY` | MISSING — no route in blueprint |
| `@minimax` | MiniMax | Music generation, cover preprocess, cloned-voice TTS | `POST /api/studio/connectors/minimax` | `MINIMAX_API_KEY` | Endpoint verified Dec 12, 2026 (below) |
| `@veo` | Google Veo | Video generation w/ native audio | — | `GOOGLE_API_KEY` | MISSING — no route in blueprint |
| `@leonardo` | Leonardo.Ai | Image/motion assets, Elements consistency, bg removal | `POST /api/studio/connectors/leonardo` | `LEONARDO_API_KEY` | v1 verified Dec 12, 2026 (below) |
| `@magnific` | Magnific AI | Creative upscaler, relight, image-to-video enhance; MCP | `POST /api/studio/connectors/magnific` | `MAGNIFIC_API_KEY` | Paste was WRONG — corrected below |
| `@stitch` | Google Stitch | UI screen generation w/ DESIGN.md tokens | — | `GOOGLE_API_KEY` | MISSING — no route in blueprint |
| `@composio` | Composio | Universal bridge to connected apps via MCP/SDK | `POST /api/studio/connectors/composio` | `COMPOSIO_API_KEY` | 1,500+ apps; approval-gated (below) |
| `@arena` | APEX Arena | Multi-model head-to-head compare | — | — | MISSING — no route in blueprint |

## Verified endpoints & corrections (checked Dec 12, 2026)

### MiniMax
- `POST https://api.minimax.io/v1/music_generation`, model `music-3.0` — VERIFIED in official docs Dec 12, 2026.
- Cover flow: `music-cover` model + `POST /v1/music_cover_preprocess` (structured `[Verse]`/`[Chorus]` lyrics + timestamps → edit words → re-render).
- Paste's `refer_audio_url` field: **NOT verified** — dropped from the connector.
- Docs note paid API availability changing Aug 2026 — **recheck before relying**.
- Voice-clone TTS route in paste (`/v1/t2a_v2`, `speech-02-hd`): carried as blueprint, recheck model/endpoint before first paid run.

### Leonardo
- Phoenix 1.0 modelId `de7d3faf-762f-48e0-b3b7-9d0ac3a3fcf3` on `POST https://cloud.leonardo.ai/api/rest/v1/generations` — VERIFIED.
- Newer models: `/api/rest/v2/generations` with a **different payload** (model string, not modelId). **Never mix v1/v2 payloads.** Connector ships v1 only.
- Paste's model roster (Flux / Nano Banana / Seedream / Hailuo / Veo via Leonardo): UNVERIFIED.

### Magnific — paste was WRONG, corrected
- Correct: `POST https://api.magnific.com/v1/ai/image-upscaler`, header **`x-magnific-api-key`**.
- Async: response carries `task_id`; poll the task endpoint until complete. Connector returns the task handle; polling route still to build/verify.
- MCP server: `https://mcp.magnific.com` (OAuth).
- "10K / 10,056px" claim: UNVERIFIED.

### Composio
- Docs say **1,500+ apps** — paste's "2,000+" is inflated. Say 1,500+.
- Sessions are the recommended pattern. Direct `tools.execute` requires a toolkit **version** — connector takes explicit `toolkit_version`.
- Publish/send/delete/change actions require Mac's per-action approval: connector enforces `approved: true` in the request body; without it, HTTP 403 and nothing executes.
- "Composio Instant / wallet" claims: UNVERIFIED.

### Voice Studio DSP (local, $0)
FFmpeg chain: pitch shift by semitones (`asetrate`/`aresample`/`atempo`) → highpass 75 Hz → warm EQ 220 Hz (+warmth dB) + presence 4.2 kHz → compressor −16 dB 4:1 → optional stereo doubler (`aecho`) → 44.1 kHz 24-bit WAV in vault. Filenames path-traversal-guarded (basename only, must resolve inside vault).

## Approval gates
Keys env-var names only, never values in chat/code/repo/frontend. Paid generation = spend = Mac's yes per run. Composio external actions = Mac's approval per action. Railway deploy = money = Mac's explicit approval naming cost. `TAILSCALE_AUTHKEY` is a secret.
