# Changelog

All notable changes to **Friday Merchant Studio** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html) (`vMAJOR.MINOR.PATCH`).

> **Note on Legacy Spec Labels:** Early commits used internal draft labels (`v2.0`, `v2.1`, `v3.1`) inside commit messages and `SKILL.md` headings before GitHub Releases and formal SemVer were adopted. Those milestones are mapped transparently to `v0.2.0`, `v0.2.1`, and `v0.3.0` below so every tag progresses cleanly up to `v1.0.0`.

---

## [1.2.0] — 2027-01-01

Major architectural upgrade uniting **four open-source video ecosystems** inside **Friday Merchant Studio** — turning it into a single **Master Creative Director & Automatic Router** across **HyperFrames**, **Lemo-Opuscar (99 code-rendered film styles)**, **Cinetic & Cinetic Studio (launch film direction)**, **Reel Factory Editor (short-form editing & tight cutting)**, **Remotion**, and **CharAI**.

### Added in `v1.2.0`
- **Unified Master Auto-Router (`SKILL.md` §5 & [`.agents/skills/friday-merchant-studio/references/connected-ecosystems.md`](./.agents/skills/friday-merchant-studio/references/connected-ecosystems.md)):** Automatically selects the best visual style, direction system, editing workflow, renderer, and audio stack from any brief (raw footage, photos, product launch, science explainer, stylized short film, or poetic storytelling).
- **Lemo-Opuscar Integration (`lemomo-ai/lemo-opuscar`, 99 code-rendered film styles):** Organized all **99 upstream film style slugs** into **7 smart routing families** (*Editorial/Paper & Print*, *Documentary/Science & Investigation*, *Painterly & Fine Art*, *Cinema/Retro & Analog*, *3D Worlds/Diorama & Product*, *Motion Graphics/UI*, and *Cartoon/Comics & Games*). License-safe integration: docs remain upstream under **CC BY-NC 4.0** (credited to *Lemo-Opuscar by Lemomo / LemoLab*, never copied verbatim into this MIT repo).
- **Cinetic & Cinetic Studio Integration (`Leonxlnx/cinetic`, MIT — Launch Film Direction):** Integrates film-grade launch direction into the router: `BRIEF.md` → `BEATS.md` connected story, single world & signature motif, smooth exponential motion (zero linear ramps/dead holds/shakes), mandatory **Join Test** across every cut, `output-big` phone-readable UI, 2-pass motion + polish loop, and restrained lockups (`<= 2.5 s`).
- **Reel Factory Video Editing Integration (Restructured MIT Synthesis):** Unifies the best capabilities from **`mareFernando03/reels-factory`** (beat-accurate HyperFrames editing, face-aware title/caption placement, QA rubric), **`ashkanRmk/reel-factory`** (multi-role editorial orchestration, sacred speaker meaning, `>=85/100` pre-render critique gate, repackage-only cover/caption updates), and **`dariusmora468/reel-editor-skill`** (10 ms RMS tight cutting, last-good-take selection, B-roll landing `0.1–0.2 s` before named words, exact IG safe zones `y: 250..1500` & `x < 930`).
- **10 ms RMS Tight Jump-Cut Analyzer ([`.agents/skills/friday-merchant-studio/scripts/tight_cut_analyzer.py`](./.agents/skills/friday-merchant-studio/scripts/tight_cut_analyzer.py)):** Pure Python + NumPy + FFmpeg tool that analyzes denoised speech on a 10 ms RMS envelope (`0.05 s` pre-roll, `0.07 s` tail pad, compresses pauses `>= 0.14 s` → `0.12 s`, `10 ms` fade-in / `40 ms` fade-out, targets max gap `<= 0.25 s`), outputs `cuts.json`, and optionally renders a click-free tightened WAV.

### Complete Feature Summary (Everything Friday Merchant Studio Can Do)
1. **Reference Reverse-Engineering (`scripts/analyze_url.py`):** Paste an Instagram Reel, YouTube, or Short URL → extracts up to 15 keyframes + scene-cut/audio metadata via `yt-dlp` + FFmpeg → saves a permanent Style Blueprint → auto-deletes temporary MP4s.
2. **Autonomous Research & Fact Verification:** Combines **Tavily** + **`gpt-researcher`** to pull current Reels trends, pacing hooks, and verified facts/sources (`facts.md` before scripting).
3. **7 Core Story Format Modes + 99 Lemo Style Families:** `beat-dump`, `poetic-hinglish`, `raw-to-final`, `editorial-3d`, `scrapbook-recap`, `charai` (2D cartoon/lip-sync), and `paper-cut-vox` (12 fps stepped science documentary), plus routing across 99 Lemo-Opuscar film styles.
4. **Launch Film & Visual Article Direction (Cinetic Rules):** Connected input-to-output story arcs, one signature motif, smooth exponential physics, Join Test, `output-big` mobile readability, and 2-pass polish loop.
5. **Raw Video & Talking-Head Editing (Reel Factory Rules):** Transcribe once (`faster-whisper`), hook promotion, last-good-take selection, `10 ms` RMS tight jump-cuts (`tight_cut_analyzer.py`), face-aware caption/title placement (`face >= 65%`), `>=85/100` critique rubric, and cover/caption repackaging with zero video re-render.
6. **Broadcast Voice, Micro-Foley & Soundtrack Audio Engine (`scripts/foley_audio_toolkit.py`):**
   - Single-take energetic everyday Hinglish female VO (`en-in-commercial-2` via `gemini-3.8-flash-lite-tts` + `edge-tts` fallbacks) and clean **Roman Hinglish** captions (`<= 0.15 s` sync).
   - 48 kHz **DeepFilterNet** denoising + broadcast presence EQ & compression.
   - **14 crisp tactile SFX generators** (paper flips/crinkles/card slaps, typewriter/text-write bursts, pen/marker strokes, animation pops, slide whooshes, eye blinks, rising counter ticks, pin snaps, focus-lock chirps, stamp thuds, "Aha!" discovery chime) on a crisp `75 Hz – 6.8 kHz` bus.
   - Original free **112 BPM Vox-style curiosity soundtrack** (`Dm9 → Bbmaj7 → Fmaj7 → C6`), auto-ducked smoothly under speech (`--no-bgm` / SFX-only also supported for Instagram trending audio).
   - **Two-pass FFmpeg `loudnorm`** into **one stereo `mix_master.wav`** (`-14.0 LUFS / -1.2 dBTP`), preventing multi-track summing overshoot.
7. **100% Free Local CPU/WebGL Rendering:** **HyperFrames** (primary HTML/SVG/GSAP/Canvas renderer with pre-baked `grain.png` & offline fonts), **Remotion** (`@remotion/three` with `gl: "angle"`), **CharAI** (Node-only 2D characters), `rembg` cutouts, `Pillow` grading, and **2-second lossless `-c:v copy` audio-only remuxing**.
8. **Manual Editability & Blocking Pre-Render QA Gate:** Editable `config.json` + ChatCut separated stems (`vo`, `sfx`, `bgm`, `mix`, `timings.json`), 100% caption proofread, `<= 0.15 s` audio-caption sync audit, 5-keyframe 9:16 safe-zone inspection, and **video-link-first delivery**.

### How the Software Works End-to-End
1. **Brief / Input:** Provide a topic, reference URL, raw talking-head video, or curated photo folder.
2. **Research & Style Routing:** Runs Step 0 research + URL blueprint extraction (if supplied) and automatically picks the matching format mode, Lemo style family, Cinetic direction laws, or Reel Factory editing pipeline.
3. **Script, Storyboard & Cuts:** Writes `facts.md` (if educational), frame-exact beat sheet (`0–2 s` hook → beats → payoff → loop), and `tight_cut_analyzer.py` cut list for raw footage.
4. **Audio Synthesis & Mastering:** Generates single-take Hinglish VO (or cleans raw speech) via DeepFilterNet 48 kHz, layers tactile paper/text/animation SFX + ducked soundtrack, and masters two-pass to **`-14.0 LUFS`**.
5. **Deterministic Local Render:** Builds & previews in **HyperFrames** / **Remotion** / **CharAI** with local fonts and pre-baked grain textures — zero paid cloud video credits.
6. **QA Gate & Delivery:** Runs caption, sync, safe-zone, and visual checks (fixing defects before final export), exports `config.json` + ChatCut stems, and delivers the clickable video link right at the top.

### Changed
- Updated `VERSION`, `.claude-plugin/plugin.json`, `SKILL.md`, `README.md`, `docs/SETUP.md`, and `docs/PACKAGES.md` to **`v1.2.0`**.
- Expanded compatibility & installation instructions for **Cinetic**, **Cinetic Studio**, **Lemo-Opuscar**, and **Reel Factory Editor**.

---

## [1.1.0] — 2027-01-01

Major audio, voiceover, and documentary explainer upgrade distilled from a live production Reel (`brain-lies-science`), bringing studio-grade tactile sound design, energetic conversational Hinglish narration, and reusable Python foley tooling directly into the skill.

### Added
- **Mode 7 — `paper-cut-vox` (Tactile Paper-Cut / Vox Science Documentary):** Deterministic **12 fps stepped ("on twos")** motion in a `24 fps` HyperFrames render, torn archival paper cards (`#FBF7EE` on `#F1E6D0`), cutting-mat grid, halftone corners, edge chromatic fringing, masking tape, pushpins, rubber stamps, red SVG marker strokes, offline local `.ttf` font loading, `facts.md` source verification, and mathematically exact code-drawn proof visuals.
- **Energetic Conversational Hinglish Female Voiceover Standard:** Defaults to **`en-in-commercial-2`** on **`gemini-3.8-flash-lite-tts`** (`--language hi-IN`) in **single-take mode** (`<long pause>` markers between scenes — 1 API call instead of 7+, consistent tone & energy, avoids `gemini-3.8-flash-tts`'s 10 req/day free-tier limit), written in everyday conversational Hinglish (not Shuddh Hindi) with clean Roman Hinglish subtitles and `edge-tts` fallbacks (`hi-IN-SwaraNeural`, `en-IN-NeerjaExpressiveNeural`, `hi-IN-MadhurNeural`).
- **Reusable Micro-Foley & Soundtrack Toolkit (`.agents/skills/friday-merchant-studio/scripts/foley_audio_toolkit.py`):** 100% free, local, deterministic 48 kHz NumPy + FFmpeg library with **14 tactile SFX generators** (paper flip/crinkle/card slap, text-write typewriter burst, pen write, marker draw, animation pop, directional whoosh slide, eye blink, rising counter ratchet tick, pushpin snap, focus-lock chirp, rubber-stamp thud, and warm "Aha!" discovery chime), plus an original **112 BPM Vox-style stereo curiosity soundtrack** (`Dm9 → Bbmaj7 → Fmaj7 → C6`).
- **Audio, Foley & Voice Reference Guide (`.agents/skills/friday-merchant-studio/references/audio-foley-and-voice.md`):** Exact EQ/compression chains, RMS silence-gap timestamp alignment, speech-envelope ducking formulas, crisp `6.8 kHz` SFX bus polish, two-pass `-14.0 LUFS` mastering, pre-baked grain PNG optimization, and `-c:v copy` fast audio-only remuxing.
- **Video-Link-First Delivery Standard:** Requires direct clickable `file:///` video link + path at the very top of every completed delivery response.

### Changed
- **Upgraded Mandatory Audio Pipeline (Section 6):** Enforces pre-mixing `vo + sfx + bgm` via two-pass FFmpeg `loudnorm=I=-14.0:TP=-1.2:LRA=7.0:linear=true` into a single stereo `<audio id="audio-mix">` stem in HyperFrames (preventing 3-track summing overshoot such as `-12.1 LUFS`) while still exporting separated editable stems to `chatcut-tracks-<project>/`.
- **Crisp SFX Clarity Standard:** Replaced dull low-pass filtering (`2.4 kHz`) with a tactile `75 Hz – 6.8 kHz` bus so paper, typewriter/text-written, and animation cues stay unmistakably audible without overpowering the voice.
- Updated `VERSION`, `.claude-plugin/plugin.json`, `SKILL.md`, `README.md`, `docs/SETUP.md`, and `docs/PACKAGES.md` to `v1.1.0`.

---

## [1.0.0] — 2027-01-01

First stable, production-grade release with full cross-platform agent packaging, automated CI/Releases, complete setup documentation, and a full toolkit/package inventory.

### Added
- **Universal Multi-Agent Compatibility:** Explicit support & setup instructions for **Claude Code**, **Antigravity**, **OpenAI Codex CLI**, **ChatGPT** (Projects / Custom GPTs / prompt pack), **Cursor**, **Windsurf**, **Gemini CLI**, **GitHub Copilot**, **OpenCode**, and **Cline / Roo Code** via [`AGENTS.md`](./AGENTS.md), [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json), and [`docs/SETUP.md`](./docs/SETUP.md).
- **Flagship Repository Design:** Custom dark editorial SVG hero banner (`assets/hero-banner.svg`), end-to-end studio pipeline diagram (`assets/pipeline-diagram.svg`), Shields.io status badges, universal compatibility matrix, format cards, and release history table in [`README.md`](./README.md).
- **Complete Setup & Recovery Guide (`docs/SETUP.md`):** Step-by-step platform-specific installation, Windows/macOS/Linux prerequisites, MCP configuration, verification checklist, and troubleshooting.
- **Complete Packages & Toolkits Inventory (`docs/PACKAGES.md`):** Documents every binary, npm/Remotion/HyperFrames package, Python `pip` dependency, companion open-source repository (`motion-graphics-skills`, `remotion-dev/skills`, `CharAI`, `gpt-researcher`), MCP server, and GitHub Release ZIP artifact.
- **Release Governance & Automation:** Added [`VERSION`](./VERSION), [`docs/RELEASING.md`](./docs/RELEASING.md), [`scripts/validate_repo.py`](./scripts/validate_repo.py), [`scripts/package_release.py`](./scripts/package_release.py), GitHub Actions CI ([`.github/workflows/ci.yml`](./.github/workflows/ci.yml)), automated release bundler ([`.github/workflows/release.yml`](./.github/workflows/release.yml)), and [`.github/release.yml`](./.github/release.yml).
- **Community & Security Standards:** Added [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`SECURITY.md`](./SECURITY.md), [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md), Issue templates, and Pull Request template with release/setup/secret checklists.
- **Portable Release Package:** Ships downloadable `friday-merchant-studio-v1.0.0.zip` and `SHA256SUMS.txt` attached to the GitHub Release.

### Changed
- Standardized the canonical skill version header from legacy draft `v3.1` to SemVer `v1.0.0` in [`.agents/skills/friday-merchant-studio/SKILL.md`](./.agents/skills/friday-merchant-studio/SKILL.md) while keeping all 6 format modes, motion grammar, audio mastering, and blocking QA Gate rules intact.
- Refined README wording and installation paths to be 100% OS-agnostic and portable across every supported AI agent runtime.

---

## [0.3.0] — 2026-12-31

*Commit: `75ff66a` · Legacy internal spec label: `v3.1`*

### Added
- **6 Non-Repetitive Format-First Modes:** `beat-dump`, `poetic-hinglish`, `raw-to-final`, `editorial-3d`, `scrapbook-recap`, and bonus 2D cartoon mode `charai`.
- **Reference Video Blueprint Analyzer (`scripts/analyze_url.py`):** Downloads reference Instagram Reels / YouTube / Shorts temporarily via `yt-dlp` (with automatic Chrome/Edge cookie fallback), samples up to 15 keyframes every 1.2s plus FFprobe/cut/audio metadata, generates permanent Markdown blueprints under `references/blueprints/`, and deletes `.tmp_ref/<style_name>/` immediately.
- **Anti-Gravity Motion Grammar Blueprints:** Added `antigravity-motion-grammar.md` distilled from 3 analyzed reference blueprints (`antigravity-ref-1.md`, `antigravity-ref-2.md`, `antigravity-ref-3.md`).
- **Autonomous Step 0 Research:** Paired Tavily (`tavily_search` / `tavily_research`) with `gpt-researcher` to evaluate pacing trends and trending audio (`--no-bgm` / SFX-only) vs. voiceover.
- **Roman Hinglish Subtitle Standard & Blocking Pre-Render QA Gate:** Requires 100% caption proofreading, `<= 0.15s` audio-to-caption sync audit, and 5-keyframe 9:16 safe-zone inspection before final MP4 export.
- Expanded `.gitignore` to block temporary reference downloads, media renders, virtualenvs, and secrets.

### Changed
- Replaced generic corporate/SaaS framing with creator visual & emotional storytelling identity and strict 100% free local CPU/WebGL rendering defaults.

---

## [0.2.1] — 2026-12-30

*Commit: `eb5ff6f` · Legacy internal spec label: `v2.1`*

### Added
- **Mode E — `3d-ui-motion`:** Added 3D WebGL UI motion graphics powered by `@remotion/three`, React Three Fiber, and Three.js (`Config.setChromiumOpenGlRenderer('angle')`), including floating device mockups, glassmorphism UI cards, 3D data visuals, and deterministic `useCurrentFrame()` animation rules.

---

## [0.2.0] — 2026-12-30

*Commit: `5f0e36e` · Legacy internal spec label: `v2.0`*

### Added
- **Mode D — `apple-ui-viral`:** Studio off-white 3-layer depth sandwich (`rembg` cutout over bold hero typography + tilted floating UI cards) with animated hand-drawn red SVG marker overlays (`stroke-dashoffset`).
- **Step 0 Auto-Research & Viral Beat Sheet:** Smart Tavily fact-checking for informational topics and beat-sheet structure (`0–2.5s` hook → `1.0–1.5s` beats → climax → CTA).
- **Anti-Slideshow Motion Physics & Manual Editability:** Prohibited static freezes (`>0.3s`), enforced continuous subtle camera push (`1.0 → 1.06`), spring physics, `config.json` editable parameters, and ChatCut Desktop separated track export.

---

## [0.1.1] — 2026-12-30

*Commit: `68907be`*

### Added
- **Live Demo Preview GIF:** Added `assets/demo-editorial-red.gif` (9:16 `editorial-red`, 8.0s, 320×569 @ 12fps, 943 KiB) embedded directly in `README.md`.

---

## [0.1.0] — 2026-12-30

*Commit: `57e5312`*

### Added
- **Initial Release of `friday-merchant-studio`:** Canonical `SKILL.md` for zero-footage 9:16 viral motion graphics using Remotion or HyperFrames.
- **3 Signature Visual Modes:** `editorial-red`, `kinetic-captions`, and `poetic-hindi`.
- **Mandatory Audio Pipeline:** `ffmpeg` 48kHz mono WAV conversion, DeepFilterNet (`deepFilter`) denoising, `-14 LUFS` loudness normalization, silence trimming (`>0.4s`), and `-22 dB` ducked music beds.
- **Smart Tool Routing & Optional MCP / Gemini CLI:** Pexafy, LottieFiles, Canva, ChatCut Desktop, and sanitized `mcp_config.example.json`.
- MIT License and `.gitignore` protecting secrets and local environments.

[1.2.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v1.2.0
[1.1.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v1.1.0
[1.0.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v1.0.0
[0.3.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.3.0
[0.2.1]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.2.1
[0.2.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.2.0
[0.1.1]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.1.1
[0.1.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.1.0
