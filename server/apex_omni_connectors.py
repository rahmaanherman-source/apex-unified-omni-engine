"""APEX Unified Omni-Engine — universal backend adapters (cleaned Dec 12, 2026).

Filed from Mac's pasted GODSPEED MASTER TAB blueprint WITH corrections.
Pasted claims are not verified truth; see SKILL.md "Verification status"
and docs/ENGINE-MATRIX.md. Corrections baked in here:

- Magnific: POST https://api.magnific.com/v1/ai/image-upscaler with
  x-magnific-api-key header (paste's endpoint/header were WRONG); async task_id.
- Composio: 1,500+ apps (not 2,000+); explicit toolkit version required;
  external actions require approved=true (Mac's per-action approval gate).
- Leonardo: v1 payload only (Phoenix modelId). Never mix v1/v2 payloads.
- MiniMax: music-3.0 on /v1/music_generation verified Dec 12, 2026;
  paste's refer_audio_url dropped as unverified. Recheck docs before
  relying (paid API availability changing Aug 2026 per docs).

Gates: API keys from environment NAMES only — never values in code, chat,
repo, or frontend. Paid generation = spend = Mac's approval per run
(enforced by the caller/UI flow; Composio enforces it in-request below).

Wire into apex_studio_server.py:
    from apex_omni_connectors import router as omni_router
    app.include_router(omni_router)
"""

import os
import subprocess
from pathlib import Path
from typing import Any, Dict, Optional

import requests
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/studio/connectors", tags=["Omni Connectors"])

VAULT_DIR = Path(os.environ.get("APEX_STUDIO_VAULT", "./apex_studio_vault")).resolve()
VAULT_DIR.mkdir(parents=True, exist_ok=True)

AUDIO_SUFFIXES = {".wav", ".mp3", ".flac", ".m4a", ".ogg"}


def _require_key(name: str) -> str:
    key = os.environ.get(name)
    if not key:
        raise HTTPException(
            status_code=400,
            detail=f"Set {name} in environment or Plug-In Vault (name only in code).",
        )
    return key


def _post_json(url: str, headers: Dict[str, str], payload: Dict[str, Any],
               timeout: int, provider: str) -> Any:
    """POST JSON and propagate failures as HTTP errors — never bare res.json()."""
    try:
        res = requests.post(url, json=payload, headers=headers, timeout=timeout)
    except requests.RequestException as exc:
        raise HTTPException(status_code=502, detail=f"{provider} request failed: {exc}") from exc
    if not res.ok:
        raise HTTPException(
            status_code=res.status_code,
            detail=f"{provider} error {res.status_code}: {res.text[:500]}",
        )
    try:
        return res.json()
    except ValueError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"{provider} returned non-JSON response: {res.text[:500]}",
        ) from exc


def _vault_path(filename: str, *, must_exist: bool) -> Path:
    """Resolve a vault filename with a path-traversal guard (basename only)."""
    name = Path(filename).name
    if not name or name != filename.strip():
        raise HTTPException(status_code=400, detail="Filename must be a plain file name, no paths.")
    if Path(name).suffix.lower() not in AUDIO_SUFFIXES:
        raise HTTPException(status_code=400, detail=f"Unsupported audio type: {name}")
    path = (VAULT_DIR / name).resolve()
    if VAULT_DIR not in path.parents:
        raise HTTPException(status_code=400, detail="Path escapes the vault.")
    if must_exist and not path.is_file():
        raise HTTPException(status_code=404, detail=f"{name} not found in vault.")
    return path


# ---------------------------------------------------------
# 1. MINIMAX MUSIC + CLONED-VOICE TTS
#    music-3.0 /v1/music_generation verified Dec 12, 2026.
#    Cover = music-cover model + /v1/music_cover_preprocess;
#    payload not yet verified — mode returns 501 until checked.
# ---------------------------------------------------------
class MiniMaxRequest(BaseModel):
    prompt: str
    lyrics: Optional[str] = None
    mode: str = "music"  # "music" | "voice_clone" | "cover_preprocess"
    voice_id: Optional[str] = None


@router.post("/minimax")
def run_minimax(req: MiniMaxRequest):
    api_key = _require_key("MINIMAX_API_KEY")
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    if req.mode == "cover_preprocess":
        raise HTTPException(
            status_code=501,
            detail="MISSING: verify /v1/music_cover_preprocess payload in current "
                   "MiniMax docs before enabling (paste's refer_audio_url unverified).",
        )

    if req.mode == "voice_clone":
        payload = {
            "model": "speech-02-hd",  # blueprint value — recheck before paid run
            "text": req.prompt,
            "voice_setting": {"voice_id": req.voice_id or "male-qn-qingse",
                              "speed": 1.0, "vol": 1.0},
            "audio_setting": {"sample_rate": 44100, "format": "wav"},
        }
        return _post_json("https://api.minimax.io/v1/t2a_v2", headers, payload,
                          timeout=60, provider="MiniMax")

    if req.mode != "music":
        raise HTTPException(status_code=400, detail=f"Unknown MiniMax mode: {req.mode}")

    payload = {
        "model": "music-3.0",
        "prompt": req.prompt,
        "lyrics": req.lyrics or "[Instrumental]\n",
        "audio_setting": {"sample_rate": 44100, "bitrate": 256000, "format": "mp3"},
    }
    return _post_json("https://api.minimax.io/v1/music_generation", headers, payload,
                      timeout=120, provider="MiniMax")


# ---------------------------------------------------------
# 2. LEONARDO.AI — v1 ONLY (Phoenix 1.0 modelId verified
#    Dec 12, 2026). Newer models use /api/rest/v2/generations
#    with a different payload — never mix v1/v2.
# ---------------------------------------------------------
class LeonardoRequest(BaseModel):
    prompt: str
    modelId: str = "de7d3faf-762f-48e0-b3b7-9d0ac3a3fcf3"  # Phoenix 1.0 (v1)
    width: int = 1280
    height: int = 720
    num_images: int = 1


@router.post("/leonardo")
def run_leonardo(req: LeonardoRequest):
    api_key = _require_key("LEONARDO_API_KEY")
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {
        "prompt": req.prompt,
        "modelId": req.modelId,
        "width": req.width,
        "height": req.height,
        "num_images": req.num_images,
        "alchemy": True,
    }
    return _post_json("https://cloud.leonardo.ai/api/rest/v1/generations",
                      headers, payload, timeout=60, provider="Leonardo")


# ---------------------------------------------------------
# 3. MAGNIFIC AI — CORRECTED endpoint/header (paste was
#    wrong). Async: response carries task_id; poll for result
#    (polling route still MISSING — see docs/APP-BLUEPRINT.md).
#    MCP alternative: https://mcp.magnific.com (OAuth).
# ---------------------------------------------------------
class MagnificRequest(BaseModel):
    image_url: str
    scale_factor: int = 2
    creativity: int = 2
    resemblance: int = 4
    prompt: Optional[str] = "Ultra-detailed 8K studio lighting, crisp textures"


@router.post("/magnific")
def run_magnific(req: MagnificRequest):
    api_key = _require_key("MAGNIFIC_API_KEY")
    headers = {"x-magnific-api-key": api_key, "Content-Type": "application/json"}
    # Payload field shapes carried from blueprint — verify against current
    # Magnific docs before the first paid run.
    payload = {
        "image": req.image_url,
        "scale_factor": f"{req.scale_factor}x",
        "creativity": req.creativity,
        "resemblance": req.resemblance,
        "prompt": req.prompt,
    }
    result = _post_json("https://api.magnific.com/v1/ai/image-upscaler",
                        headers, payload, timeout=90, provider="Magnific")
    return {"status": "submitted", "result": result,
            "note": "Async task — poll task_id for the finished upscale."}


# ---------------------------------------------------------
# 4. VOICE STUDIO DSP CHAIN (local FFmpeg, $0)
#    Pitch, warmth EQ, presence, compression, wide double.
# ---------------------------------------------------------
class VoiceStudioDspRequest(BaseModel):
    vocalName: str = "lead_vocal.wav"
    pitchSemitones: float = 0.0  # e.g. -2.0 deeper, +3.0 harmony layer
    warmthDb: float = 2.5
    addWideDouble: bool = True
    outputName: str = "VOICE_STUDIO_PROCESSED.wav"


@router.post("/voice-studio-dsp")
def run_voice_studio_dsp(req: VoiceStudioDspRequest):
    src = _vault_path(req.vocalName, must_exist=True)
    out = _vault_path(req.outputName, must_exist=False)

    pitch_ratio = 2 ** (req.pitchSemitones / 12.0)
    filters = [
        f"asetrate=44100*{pitch_ratio:.5f},aresample=44100,atempo={1.0 / pitch_ratio:.5f}",
        f"highpass=f=75,equalizer=f=220:t=q:w=1.0:g={req.warmthDb},"
        "equalizer=f=4200:t=q:w=1.2:g=3.0",
        "acompressor=threshold=-16dB:ratio=4:attack=8:release=110",
    ]
    if req.addWideDouble:
        filters.append("aecho=0.8:0.88:22:0.25")

    try:
        proc = subprocess.run(
            ["ffmpeg", "-y", "-i", str(src),
             "-af", ",".join(filters),
             "-ar", "44100", "-c:a", "pcm_s24le", str(out)],
            check=False, capture_output=True, text=True, timeout=300,
        )
    except FileNotFoundError as exc:
        raise HTTPException(status_code=500, detail="ffmpeg not installed on server.") from exc
    except subprocess.TimeoutExpired as exc:
        raise HTTPException(status_code=504, detail="Voice Studio DSP timed out.") from exc
    if proc.returncode != 0 or not out.is_file():
        raise HTTPException(
            status_code=500,
            detail=f"FFmpeg DSP failed: {proc.stderr[-500:]}",
        )
    return {"status": "processed", "output_url": f"/vault/{out.name}"}


# ---------------------------------------------------------
# 5. COMPOSIO UNIVERSAL APP ROUTER (1,500+ apps per docs)
#    Sessions recommended; direct execute needs toolkit
#    version. Mac approval gate: approved=true required.
# ---------------------------------------------------------
class ComposioActionRequest(BaseModel):
    app_slug: str        # e.g. "GMAIL", "GOOGLEDRIVE", "SHOPIFY", "SLACK"
    action_name: str     # e.g. "GMAIL_SEND_EMAIL", "SHOPIFY_CREATE_PRODUCT"
    params: Dict[str, Any] = Field(default_factory=dict)
    entity_id: str = "mac_titan_principal"
    toolkit_version: str  # required for direct tools.execute — no silent default
    approved: bool = False  # Mac's per-action approval; publish/send/delete/change


@router.post("/composio")
def run_composio_action(req: ComposioActionRequest):
    if not req.approved:
        raise HTTPException(
            status_code=403,
            detail="Approval gate: Composio actions that publish/send/delete/change "
                   "external accounts require Mac's explicit approval (approved=true).",
        )
    api_key = _require_key("COMPOSIO_API_KEY")
    try:
        from composio import Composio
    except ImportError as exc:
        raise HTTPException(
            status_code=500,
            detail="Install `composio` (`pip install composio`) on server.",
        ) from exc
    try:
        client = Composio(api_key=api_key)
        result = client.tools.execute(
            slug=req.action_name,
            arguments=req.params,
            user_id=req.entity_id,
            version=req.toolkit_version,
        )
    except Exception as exc:  # provider SDK errors propagate, never fake success
        raise HTTPException(status_code=502, detail=f"Composio error: {exc}") from exc
    return {"status": "executed", "app": req.app_slug, "result": result}
