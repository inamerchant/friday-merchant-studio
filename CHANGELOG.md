# Changelog

All notable changes to **Friday Merchant Studio** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html) (`vMAJOR.MINOR.PATCH`).

> **Note on Legacy Spec Labels:** Early commits used internal draft labels (`v2.0`, `v2.1`, `v3.1`) inside commit messages and `SKILL.md` headings before GitHub Releases and formal SemVer were adopted. Those milestones are mapped transparently to `v0.2.0`, `v0.2.1`, and `v0.3.0` below so every tag progresses cleanly up to `v1.0.0`.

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

[1.1.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v1.1.0
[1.0.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v1.0.0
[0.3.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.3.0
[0.2.1]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.2.1
[0.2.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.2.0
[0.1.1]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.1.1
[0.1.0]: https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.1.0
