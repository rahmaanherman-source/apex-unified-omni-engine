---
name: apex-vocal-timing
description: Map lyrics, cadence, and beat markers from a full song mix or dry vocal for APEX Studio. Use when rebuilding an instrumental, preserving the original BPM and performance timing, making a Suno reference take, or mixing the original recorded vocal over new production.
---

# APEX Vocal Timing

## Establish the reference

1. Identify the exact source mix and version. Get playable audio. Record the filename, duration, and file fingerprint if available. If only an email or attachment listing is accessible, report that the audio is pending and leave the timing map empty.
2. Use the full mix for transcription and timing. Keep its start as time zero, including lead-in silence. If the studio session exposes markers or a tempo map, import them and verify their alignment with the source. For a rendered MP3, derive markers by listening and inspecting the waveform. Never assume it contains session markers.
3. Transcribe the actual words, repeats, ad-libs, and overlaps by ear or with available transcription tools. Check the draft against playback at normal and reduced speed. Flag masked or ambiguous words as `[unclear]` with timestamps. Keep separate rows for overlapping vocal layers. Word alignment in a dense mix is an estimate until checked by ear.
4. Locate the first confirmed downbeat, meter, and BPM. Check later downbeats and section boundaries for half-time or double-time ambiguity, tempo drift, and meter changes. Retain any pickup before bar 1. For steady tempo, quarter-note spacing is 60 / BPM seconds. For changing tempo or live drift, anchor a tempo map to observed beats. For a dry vocal with no session grid or aligned mix, record absolute timings and leave BPM and musical positions unverified.

## Map the performance

Return a timestamped transcript and a CSV with this header:

```csv
kind,label,start_ms,end_ms,bar,beat,offset_ms,layer,status,notes
```

- Use marker kinds `downbeat`, `section`, `beat_cue`, `phrase`, `word`, `ad_lib`, and `rest` as needed. Mark the intro, hook, verses, transitions, and outro, including beat drops or stops the vocal reacts to.
- Use elapsed milliseconds from source time zero. Mark bar and beat starting at 1, with bar 0 for pickups. Use a signed offset from the named grid beat to capture early or late attacks. Leave unverified fields blank. For point markers, leave the end blank.
- Capture exact phrasing as heard, including clipped words, holds, breaths, gaps, and ad-libs that define the pocket. Mark rows `verified`, `estimated`, or `unclear` based on direct review. Keep the measured timestamps even when they fall off the grid.
- Compare the map to playback at the beginning, middle, and end, and check every section boundary. Use the map as the source of truth for new production. Keep any correction traceable to the reference version.

## Rebuild and verify

1. Rebuild the instrumental on the confirmed tempo and section map. Change sounds as requested while keeping groove, section lengths, downbeats, cue points, and space for the vocal. Keep time stretching and quantization off for the original vocal. Align a dry vocal to the reference offset and confirm it stays in sync throughout.
2. For Suno, use the verified mix as an audio reference and select the user's saved voice only for a reference or generated take when requested. Supply the checked lyrics and arrangement if the chosen workflow supports them. Test one priority song before spending credits on a batch. A generated take may drift or rephrase. Compare it with the map and report the mismatches. For exact timing, use a DAW or equivalent timeline and edit the rebuilt beat around the original vocal.
3. When the dry vocal is available, place that recording over the rebuilt beat. Mix and master after checking the hook and verse entrances, ad-libs, pauses, and ending against the reference. If the full mix is the only source, deliver the transcription and map and report whether a clean original vocal is available for the final. Label generated vocals explicitly.
4. Keep recordings, transcripts, and per-song exports in the owner's audio workspace. Commit workflow files only. Report the source version, tempo and meter, unresolved words, timing deviations, and exports actually verified.
