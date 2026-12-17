# AI VIDEO STUDIO BLUEPRINT — T HOME UNIFIED AI WORKSPACE

- **Project:** T HOME – UNIFIED AI WORKSPACE
- **Module:** `08_AI_VIDEO_STUDIO`
- **Date:** 2026-12-17

---

## 1. Functional Reference & Voice Standard

- **Functional Reference:** **DG Dubbing Studio v2.1.8** is recorded strictly as a **functional and layout reference** (workflow structure, batch queue, dubbing/subtitle/audio ergonomics) — **not** a requirement to copy its UI verbatim.
- **Preferred Voiceover Profile:**
  - **Gender & Age:** Mature male (nam trưởng thành)
  - **Tone & Timbre:** Warm, deep, thick/rich, resonant, inner strength (trầm ấm, dày, nội lực)
  - **Delivery:** Clear articulation, inspiring and authoritative pacing (phát âm rõ ràng, truyền cảm hứng)

---

## 2. Core Capabilities Matrix (19 Agreed Pillars)

| # | Capability | Role in T HOME Pipeline |
|---|---|---|
| 1 | **Licensed Source Video Library** | Verified licensed footage index on Synology NAS / local staging with metadata & license provenance. |
| 2 | **Video Analysis** | Automated scene detection, transcript extraction, visual/hook analysis before scripting. |
| 3 | **Storytelling** | Script structure, pacing, hook design, emotional arc aligned with channel tone. |
| 4 | **Storyboard** | Shot-by-shot visual plan mapping script beats to scenes, B-roll, and overlays. |
| 5 | **Timeline & Editing** | Non-destructive EDL/timeline assembly, cut lists, transitions, and FFmpeg/render dispatch. |
| 6 | **Dubbing** | Voice replacement & lip/timing alignment across source/target languages. |
| 7 | **TTS (Text-to-Speech)** | High-fidelity voice synthesis locked to the preferred mature warm-deep male voice preset. |
| 8 | **Subtitle & SRT** | Accurate timecoded `.srt`/`.ass` generation, line-length & readability constraints. |
| 9 | **Translation** | Context-aware localization preserving tone, idioms, and spoken timing. |
| 10 | **Audio Processing** | Loudness normalization (LUFS), noise reduction, EQ/compression, music ducking. |
| 11 | **Batch Processing** | Multi-job queue executed on Dell Worker under L570 Master orchestration. |
| 12 | **Video Preview** | Interactive low-latency preview before committing full render. |
| 13 | **Presets** | Versioned render, audio, subtitle, and voice presets stored in T HOME registry. |
| 14 | **Pre-Export Quality Gate** | Automated checks (audio sync, LUFS, missing frames, SRT overlap, resolution, bitrate) before final export. |
| 15 | **AI Cross-Checking** | Peer review between Claude and Antigravity (e.g., one drafts/edits, the other audits script, timing, and QA). |
| 16 | **Skill Management** | Versioned video/media skills governed by `02_SKILL_REGISTRY/`. |
| 17 | **Token & Quota Guard** | Track API/model usage, enforce budget caps, fallback cleanly without silent failures. |
| 18 | **Checkpoint & Handover** | Persist job checkpoints and handover docs so work resumes seamlessly between Dell and PC at home. |
| 19 | **Archive & Recovery** | SHA256-verified NAS archival, local staging cleanup only after hash confirmation, and fast rollback. |
