<div align="center">

![Friday Merchant Studio Hero Banner](./assets/hero-banner.svg)

# Friday Merchant Studio

**Universal AI Agent Skill for Visual Storytelling, 9:16 Reels & 2D/3D Motion Graphics — 100% Free Local CPU/WebGL Rendering.**

[![Latest Release](https://img.shields.io/github/v/release/inamerchant/friday-merchant-studio?style=for-the-badge&color=C8102E&label=Release)](https://github.com/inamerchant/friday-merchant-studio/releases/latest)
[![CI](https://img.shields.io/github/actions/workflow/status/inamerchant/friday-merchant-studio/ci.yml?branch=main&style=for-the-badge&label=CI)](https://github.com/inamerchant/friday-merchant-studio/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-F2B84B?style=for-the-badge)](./LICENSE)
[![Agent Skills Compatible](https://img.shields.io/badge/Agent_Skills-Compatible-111827?style=for-the-badge)](https://agentskills.io/specification)
[![Cost: 100% Free Local](https://img.shields.io/badge/Local_Render-100%25_Free-15803D?style=for-the-badge)](./docs/PACKAGES.md)
[![GitHub Stars](https://img.shields.io/github/stars/inamerchant/friday-merchant-studio?style=for-the-badge&color=1F2937)](https://github.com/inamerchant/friday-merchant-studio/stargazers)

**Works With:** `Claude Code` · `Antigravity` · `OpenAI Codex` · `ChatGPT` · `Cursor` · `Windsurf` · `Gemini CLI` · `GitHub Copilot` · `OpenCode` · `Cline / Roo Code`

[**Quick Start**](#-quick-start) · [**How It Works**](#-how-the-studio-works-end-to-end) · [**Connected Ecosystems**](#-connected-film-direction--editing-ecosystems-v120) · [**Setup Guide**](./docs/SETUP.md) · [**All Packages**](./docs/PACKAGES.md) · [**Releases (`v1.2.0`)**](https://github.com/inamerchant/friday-merchant-studio/releases) · [**Changelog**](./CHANGELOG.md)

</div>

---

## Complete Capabilities — What Friday Merchant Studio Can Do

| Capability | What It Does | Powered By |
| :--- | :--- | :--- |
| **Auto-Routing Creative Director** | Reads your brief (topic, URL, raw video, or photos) and automatically selects the right style, direction rules, editing workflow, renderer, and audio stack. | `SKILL.md` §5 + [`connected-ecosystems.md`](./.agents/skills/friday-merchant-studio/references/connected-ecosystems.md) |
| **Reference-to-Blueprint Analyzer** | Downloads an Instagram Reel / YouTube / Short temporarily, extracts up to 15 keyframes + scene-cut/audio metadata, saves a Markdown blueprint, and deletes temp MP4s immediately. | `scripts/analyze_url.py` (`yt-dlp` + `ffmpeg`) |
| **Autonomous Research & Fact Check** | Researches live Reels pacing trends, hooks, and verified facts/dates/sources (`facts.md`) before scripting. | **Tavily** MCP + `gpt-researcher` |
| **7 Formats + 99 Film Style Families** | Core story modes (`beat-dump`, `poetic-hinglish`, `raw-to-final`, `editorial-3d`, `scrapbook-recap`, `charai`, `paper-cut-vox`) plus smart routing across **99 code-rendered film styles**. | [`lemomo-ai/lemo-opuscar`](https://github.com/lemomo-ai/lemo-opuscar) *(taxonomy routed)* |
| **Launch Film Direction** | Connected story arcs, signature motif, smooth exponential motion (no dead holds/linear ramps/shakes), mandatory **Join Test**, `output-big` phone UI, and 2-pass polish loop. | [`Leonxlnx/cinetic`](https://github.com/Leonxlnx/cinetic) *(MIT)* |
| **Raw Video Tight-Cutting & Editing** | Transcribe once, hook promotion, last-good-take selection, **10 ms RMS jump-cutting** (`tight_cut_analyzer.py`), face-aware captions (`face >= 65%`), `>=85/100` critique gate, and cover repackaging without re-rendering video. | Restructured MIT synthesis (`reels-factory` + `reel-factory` + `reel-editor`) |
| **Energetic Hinglish Voiceover** | Single-take everyday conversational Hinglish female VO (`en-in-commercial-2`, `gemini-3.8-flash-lite-tts`), clean **Roman Hinglish** captions (`<= 0.15 s` sync), and `edge-tts` offline fallbacks. | `gemini-api tts` / `edge-tts` |
| **Tactile SFX, Soundtrack & `-14 LUFS`** | 48 kHz DeepFilterNet denoise, **14 crisp SFX generators** (paper, text-write, marker, eye blinks, pops, ratchet ticks, stamps, discovery chime) on a `75 Hz–6.8 kHz` bus, auto-ducked **112 BPM curiosity soundtrack**, and **two-pass `-14.0 LUFS`** single-track master. | `scripts/foley_audio_toolkit.py` + DeepFilterNet + FFmpeg |
| **100% Free Local CPU/WebGL Render** | Zero paid video credits. Fast HTML/SVG/GSAP/Canvas (**HyperFrames** with pre-baked `grain.png`), **Remotion** (`@remotion/three`, `gl: "angle"`), **CharAI** 2D cartoons, and **2 s lossless `-c:v copy` audio remux**. | HyperFrames · Remotion · CharAI · `rembg` · `Pillow` |
| **Editability & Blocking QA Gate** | Editable `config.json` + ChatCut separated stems (`vo`, `sfx`, `bgm`, `mix`, `timings.json`), 100% caption proofread, `<= 0.15 s` sync check, 5-keyframe 9:16 safe-zone audit, and **video-link-first delivery**. | `hyperframes check/snapshot` · `ffprobe` · `ebur128` |

---

## Connected Film, Direction & Editing Ecosystems (`v1.2.0`)

Friday Merchant Studio connects **four major production ecosystems** so you never have to choose tools manually:

| Ecosystem | Upstream Repo | License | Role in the Studio |
| :--- | :--- | :--- | :--- |
| **HyperFrames** | Local CLI (`hyperframes`) | Upstream | Primary deterministic HTML/CSS/SVG/GSAP/Canvas renderer (single `<audio id="audio-mix">`, pre-baked `grain.png`, fast CPU rendering). |
| **Lemo-Opuscar** *(99 Film Styles)* | [`lemomo-ai/lemo-opuscar`](https://github.com/lemomo-ai/lemo-opuscar) | Code: MIT · Docs: CC BY-NC 4.0 | Style universe of 99 code-rendered aesthetics organized into 7 routing families *(docs credited to Lemomo / LemoLab; not vendored verbatim)*. |
| **Cinetic & Cinetic Studio** | [`Leonxlnx/cinetic`](https://github.com/Leonxlnx/cinetic) | **MIT** | Launch film & visual article director's framework (9 quality laws, `BRIEF`→`BEATS`, Join Test, Polish Loop, smooth motion kit). |
| **Reel Factory Editor** | Synthesized from [`mareFernando03/reels-factory`](https://github.com/mareFernando03/reels-factory), [`ashkanRmk/reel-factory`](https://github.com/ashkanRmk/reel-factory), [`dariusmora468/reel-editor-skill`](https://github.com/dariusmora468/reel-editor-skill) | **MIT** | Raw footage → tight edited 9:16 Reels (10 ms RMS jump-cuts via `scripts/tight_cut_analyzer.py`, face-aware placement, beat-accurate cuts, `>=85/100` critique rubric). |

> See full routing rules, all 99 style slugs, and setup commands in [**`references/connected-ecosystems.md`**](./.agents/skills/friday-merchant-studio/references/connected-ecosystems.md).

---

## How the Studio Works End-to-End

1. **Brief / Input:** Drop a topic idea, reference URL, raw talking-head recording, or curated photo folder.
2. **Research & Automatic Routing:** Runs Step 0 research (Tavily + `gpt-researcher`) and URL blueprint extraction (if supplied), then automatically selects the right **story format**, **Lemo style family**, **Cinetic launch rules**, or **Reel Factory editing pipeline**.
3. **Script, Storyboard & Tight Cuts:** Writes `facts.md` (with verified sources), a frame-exact beat sheet (`0–2 s` hook → core beats → payoff → loop), and runs `scripts/tight_cut_analyzer.py` on raw speech (`0.05 s` pre-roll, `0.07 s` tail, pauses `>= 0.14 s` → `0.12 s`, click-free `10 ms / 40 ms` fades).
4. **Audio Synthesis, Micro-Foley & Mastering:** Generates single-take everyday Hinglish female VO (or cleans raw speech) with DeepFilterNet 48 kHz, layers crisp paper/text/animation micro-foley + auto-ducked 112 BPM curiosity soundtrack (`--no-bgm` supported for IG trending audio), and runs two-pass FFmpeg `loudnorm` to **`-14.0 LUFS / -1.2 dBTP`** into a single stereo `mix_master.wav`.
5. **Deterministic Local Render:** Renders `1080×1920` MP4 locally via **HyperFrames**, **Remotion**, or **CharAI** using offline fonts and pre-baked grain textures (audio-only changes remux losslessly in ~2 s via `-c:v copy`).
6. **Blocking QA Gate & Delivery:** Proofs every Roman Hinglish caption, audits sync (`<= 0.15 s`), inspects 5+ keyframes in the 9:16 safe zone, verifies final MP4 loudness (`ebur128`), exports editable `config.json` + ChatCut stems, and puts the **clickable video link right at the top** of the delivery.

---

## Why Friday Merchant Studio?

Most AI video workflows either burn paid cloud credits or output repetitive, robotic slideshows with noisy audio and broken captions. **Friday Merchant Studio** turns your coding or chat agent into a disciplined, reference-driven visual storytelling director:

- **Format-First, Anti-Repetition Architecture:** Choose **one** of **7 distinct story formats** per Reel so consecutive videos never look like the same recycled template.
- **Link-to-Blueprint Analyzer (`scripts/analyze_url.py`):** Paste an Instagram Reel, YouTube video, or Short URL — it extracts keyframes and cut/audio pacing metadata into a permanent Markdown Style Blueprint, then **immediately deletes temporary video downloads**.
- **Broadcast-Ready Local Audio & Tactile Foley:** Single-take energetic Hinglish female voiceover (`en-in-commercial-2` via `gemini-3.8-flash-lite-tts` or `edge-tts` fallback) → `ffmpeg` 48kHz mono WAV → **DeepFilterNet** denoising → crisp **paper, text-written & animation micro-foley** (`scripts/foley_audio_toolkit.py`) + auto-ducked 112 BPM curiosity soundtrack → **two-pass `-14.0 LUFS`** single-track master (or `--no-bgm` / SFX-only for Instagram trending audio).
- **100% Free CPU / WebGL Rendering:** Built for laptops without dedicated GPUs using **Remotion** (`@remotion/three` with `gl: "angle"`), **HyperFrames**, **CharAI**, `rembg`, `Pillow`, and **ChatCut Desktop** multi-track exports. Never burns paid Runway, Kling, or cloud video credits unless you explicitly approve.
- **Blocking Pre-Render QA Gate:** No video is marked complete until **100% caption proofreading**, **`<= 0.15s` audio-to-caption sync**, and **5-keyframe 9:16 safe-zone inspection** pass.

---

## Works Everywhere — Universal AI Agent Compatibility

Because the studio follows the open [`SKILL.md`](https://agentskills.io/specification) + [`AGENTS.md`](./AGENTS.md) standard and ships a Claude plugin manifest ([`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json)), **every major AI assistant can run it**:

| AI Platform / Agent | Support Status | Install / Load Method |
| :--- | :---: | :--- |
| **Claude Code** | Full Native | `npx skills add inamerchant/friday-merchant-studio` or plugin manifest (`.claude-plugin/plugin.json`) |
| **Antigravity** | Full Native | `npx skills add inamerchant/friday-merchant-studio` (workspace `.agents/skills/` or global `~/.gemini/config/skills/`) |
| **OpenAI Codex CLI** | Full Native | `npx skills add inamerchant/friday-merchant-studio` + auto-reads root [`AGENTS.md`](./AGENTS.md) |
| **ChatGPT** *(Plus / Team / Custom GPTs / Projects)* | Full Guide + Zip | Upload `SKILL.md` + `references/blueprints/*.md` (or release `.zip`) as Project/GPT Knowledge — see [`docs/SETUP.md`](./docs/SETUP.md#chatgpt-projects--custom-gpts) |
| **Cursor** | Full Native | `npx skills add inamerchant/friday-merchant-studio` or copy into `.cursor/rules/` |
| **Windsurf** | Full Native | `npx skills add inamerchant/friday-merchant-studio` or copy into `.windsurf/rules/` |
| **Gemini CLI** | Full Native | `npx skills add inamerchant/friday-merchant-studio` or copy into `~/.gemini/skills/` |
| **GitHub Copilot** | Supported | Reads root [`AGENTS.md`](./AGENTS.md) or reference `SKILL.md` from `.github/copilot-instructions.md` |
| **OpenCode / Cline / Roo Code / Goose** | Supported | Universal `SKILL.md` + `AGENTS.md` discovery |

> Full copy-paste installation commands for every platform are in [**`docs/SETUP.md`**](./docs/SETUP.md).

---

## Demo Preview

<table>
  <tr>
    <td align="center" width="340">
      <img src="./assets/demo-editorial-red.gif" width="270" alt="Friday Merchant Studio editorial-red 9:16 demo preview" />
      <br />
      <sub><code>editorial-red</code> · 1080×1920 (9:16) · 8.0s preview GIF (943 KiB)</sub>
    </td>
    <td valign="top">
      <h3>What You're Seeing</h3>
      <p>High-contrast editorial motion graphics rendered locally using the <b>Friday Merchant Studio</b> pipeline — bold tight-tracked typography, B&amp;W subject cutouts with crimson rim accents, geometric framing, snappy spring entrances, and beat-synced pacing.</p>
      <h4>End-to-End Guarantees</h4>
      <ul>
        <li><b>0–2s instant scroll-stop hook</b> (no slow logo intros)</li>
        <li><b>Zero dead zones</b> (continuous subtle drift &amp; tight cuts)</li>
        <li><b>Roman Hinglish subtitles</b> (prevents Devanagari font glitches)</li>
        <li><b>Editable <code>config.json</code></b> + ChatCut multi-track stems</li>
        <li><b>Zero secrets / PII</b> stored in skills or configs</li>
      </ul>
      <p>
        <a href="./docs/SETUP.md"><strong>Follow the Setup Guide →</strong></a>
      </p>
    </td>
  </tr>
</table>

---

## End-to-End Pipeline

![Friday Merchant Studio Production Pipeline](./assets/pipeline-diagram.svg)

---

## 7 Non-Repetitive Story Format Modes

Pick **one** format per video — never mix conflicting styles or repeat the same dark-card template back-to-back:

| Mode | Best For | Visual & Motion Language | Audio Strategy |
| :--- | :--- | :--- | :--- |
| **`beat-dump`** | Monthly recaps, travel/street sets, golden-hour series | 10–12 hero shots or muted Reel B-roll, `1.2–1.8s` cuts, 3-split retro frames & 4-square montage grids, subtle camera push/zoom-out. | Silent or SFX-only (`--no-bgm`) for Instagram trending audio. |
| **`poetic-hinglish`** | Shayari, sunsets, moody streets, emotional storytelling | 35mm film grain, letterbox framing, calm negative space, `Playfair Display` / `Cormorant Garamond` / thin typewriter type, Roman Hinglish captions. **No neon particles or SaaS cards.** | Soft Hinglish/Hindi/Urdu VO + minimal ambient/piano underscore. |
| **`raw-to-final`** | Editing flex, lighting breakdowns, BTS reveals | Opens `00:00–00:02` on the finished hero shot first, then cuts to raw unedited frame, gear/location BTS, and graded reveal. | Crisp shutter/whoosh SFX + beat-synced cuts (VO optional). |
| **`editorial-3d`** | Explainers, myth-busting, tech/AI breakdowns | `@remotion/three` (`gl: "angle"`) 3D glass cards, tilted floating UI widgets, red SVG marker overlays (`stroke-dashoffset`), `rembg` 3-layer depth cutouts, kinetic captions. | Punchy VO + ducked BGM (`-22 dB`) + UI/marker/whoosh SFX. |
| **`scrapbook-recap`** | Year-end recaps, milestones, *"Photos I didn't post"* | Tactile paper/polaroid page-flip transitions, minimal date/location stamps, warm nostalgia, zero tech clutter. | Paper-flip/shutter SFX or subtle bed (`--no-bgm` supported). |
| **`charai`** *(2D Bonus)* | Parables, skits, animated explainers, lip-sync stories | Deterministic local 2D character animation & lip-sync via [`CharAI`](https://github.com/riponcm/CharAI), rendered to MP4 or transparent WebM/ProRes/PNG frames. | Lip-synced VO + light SFX composited in HyperFrames/Remotion. |
| **`paper-cut-vox`** | Science & perception explainers, illusions, *"why does X happen?"* | 12 fps stepped ("on twos") torn archival paper cards, halftone corners, tape/pins/stamps, red SVG markers, pre-baked grain PNG, `facts.md` verified proof visuals. | Energetic Hinglish female VO + crisp paper/text/animation micro-foley + ducked 112 BPM curiosity soundtrack (`-14.0 LUFS`). |

---

## Quick Start

### 1. Install the Skill (1 Command)

```bash
# Project-local install (recommended for teams & version pinning)
npx skills add inamerchant/friday-merchant-studio

# Global install across all workspaces
npx skills add inamerchant/friday-merchant-studio -g
```

> Or download the portable release bundle **`friday-merchant-studio-v1.2.0.zip`** (with `SHA256SUMS.txt`) from the [**Latest GitHub Release**](https://github.com/inamerchant/friday-merchant-studio/releases/latest) — ideal for **ChatGPT**, offline setups, or manual folder installs.

### 2. Run the Reference Blueprint Analyzer *(Optional)*

```bash
pip install -U yt-dlp
python .agents/skills/friday-merchant-studio/scripts/analyze_url.py "<reel_or_youtube_url>" "<style_name>"
```

- Automatically cleans up `.tmp_ref/<style_name>/` after writing `references/blueprints/<style_name>.md`.
- Supports `--extract-only` to visually inspect keyframes before finalizing with `--cleanup-only <style_name>`.

### 3. Try an Example Prompt

> **Poetic Hinglish Reel:**
> Using `friday-merchant-studio` in `poetic-hinglish` mode, turn `shayari.wav` into a 35-second 9:16 film. Run DeepFilterNet 48kHz cleanup (`-14 LUFS`), use `Cormorant Garamond` + clean Roman Hinglish subtitles (`<= 0.15s` sync), subtle 35mm grain, and pass the 5-keyframe QA Gate before exporting.

> **Editorial 3D Explainer:**
> Using `friday-merchant-studio` in `editorial-3d` mode, research 3 verified facts on `[topic]`, build a tight beat sheet with a 0–2s hook, render 3D floating cards via `@remotion/three` (`gl: "angle"`), export editable `config.json` + ChatCut tracks, and pass all Pre-Render QA checks.

> **Beat-Dump Photo Recap (Trending Audio Ready):**
> Using `friday-merchant-studio` in `beat-dump` mode, sequence 10 hero shots from `./photos/` with `1.4s` cuts and 3-split retro frames, exporting `--no-bgm` (SFX-only) so I can attach a trending Instagram song.

---

## Packages & Connected Toolkits

Every required binary, npm package, Python library, companion open-source repo, and optional MCP server is cataloged with install commands in [**`docs/PACKAGES.md`**](./docs/PACKAGES.md).

| Layer | Packages / Toolkits | Role |
| :--- | :--- | :--- |
| **Skill Package** | `inamerchant/friday-merchant-studio` · Release `.zip` | Canonical `SKILL.md`, blueprints, `analyze_url.py`, `foley_audio_toolkit.py` & `tight_cut_analyzer.py` |
| **Core Runtimes** | `Node.js` (20+/22+ LTS) · `Python` (3.10+) · `ffmpeg` / `ffprobe` | Local rendering, scripting & media inspection |
| **Video & 3D** | `remotion` · `@remotion/cli` · `@remotion/three` · `@react-three/fiber` · `three` · `hyperframes` | 2D / 2.5D / 3D WebGL local CPU rendering |
| **Audio & Vision** | `deepfilternet` (`deepFilter`) · `rembg` · `onnxruntime` · `Pillow` · `yt-dlp` | 48kHz denoising, `-14 LUFS` mastering, cutouts & reference analysis |
| **Research** | `gpt-researcher` · `langchain-google-genai` · **Tavily** MCP | Autonomous trend & fact research (DuckDuckGo fallback) |
| **Companion Skills** | [`motion-graphics-skills`](https://github.com/imMamdouhaboammar/motion-graphics-skills) · [`remotion-dev/skills`](https://github.com/remotion-dev/skills) · [`CharAI`](https://github.com/riponcm/CharAI) | 64 motion skills, official Remotion skills, 2D character engine |
| **Optional MCPs** | `pexafy` · `lottiefiles` · `canva` · `tavily` · **ChatCut Desktop** | Stock photos, vectors, covers, search & multi-track timeline export |

*All API keys stay strictly in your own environment variables (`GEMINI_API_KEY`, `TAVILY_API_KEY`). Copy [`mcp_config.example.json`](./mcp_config.example.json) (URLs only — zero secrets) to configure optional MCP servers.*

---

## Repository Structure

```text
friday-merchant-studio/
├── .agents/skills/friday-merchant-studio/
│   ├── SKILL.md                          # Canonical master router specification (v1.2.0)
│   ├── references/
│   │   ├── audio-foley-and-voice.md      # Hinglish TTS, tactile micro-foley & -14.0 LUFS mastering guide
│   │   ├── connected-ecosystems.md       # HyperFrames, Lemo-Opuscar (99 styles), Cinetic & Reel Factory router
│   │   └── blueprints/                   # Antigravity motion grammar & 3 reference blueprints
│   └── scripts/
│       ├── analyze_url.py                # yt-dlp + FFmpeg Link-to-Style-Blueprint analyzer
│       ├── foley_audio_toolkit.py        # 14 SFX generators, Vox soundtrack & two-pass loudnorm helper
│       └── tight_cut_analyzer.py         # 10 ms RMS tight jump-cut analyzer + click-free FFmpeg filter
├── .claude-plugin/plugin.json            # Claude Code plugin manifest
├── .github/
│   ├── ISSUE_TEMPLATE/                   # Bug & feature/format request forms
│   ├── PULL_REQUEST_TEMPLATE.md          # Release/setup/security PR checklist
│   ├── release.yml                       # Automated release-note categorization
│   └── workflows/
│       ├── ci.yml                        # Skill, syntax, link & zero-secret validator
│       └── release.yml                   # Auto-builds ZIP + SHA256SUMS + GitHub Release on v* tags
├── assets/
│   ├── hero-banner.svg                   # Custom editorial SVG hero banner
│   ├── pipeline-diagram.svg              # End-to-end studio workflow diagram
│   └── demo-editorial-red.gif            # Live 9:16 editorial-red preview GIF
├── docs/
│   ├── SETUP.md                          # Setup guide for every AI platform & OS
│   ├── PACKAGES.md                       # Complete packages, binaries & MCP inventory
│   └── RELEASING.md                      # SemVer policy, checklist & automated releases
├── scripts/
│   ├── validate_repo.py                  # Repo, link, version & secret/PII scanner
│   └── package_release.py                # Deterministic release ZIP + SHA-256 generator
├── AGENTS.md                             # Universal agent router (Codex, Copilot, OpenCode, etc.)
├── CHANGELOG.md                          # Keep a Changelog history (v0.1.0 → v1.2.0)
├── CODE_OF_CONDUCT.md                    # Community standards
├── CONTRIBUTING.md                       # Contribution & blueprint guide
├── LICENSE                               # MIT License
├── SECURITY.md                           # Security & zero-secret policy
├── VERSION                               # Single source of truth version (1.2.0)
└── mcp_config.example.json               # Sanitized MCP server endpoints (zero secrets)
```

---

## Releases & Versioning

Every meaningful upgrade publishes a **new Semantic Version GitHub Release** (`v0.1.0` → `v0.2.0` → `v0.3.0` → `v1.0.0` → `v1.1.0`…) with updated **Setup Guide links**, **Package changes**, **Changelog entries**, and a downloadable **`friday-merchant-studio-vX.Y.Z.zip` + `SHA256SUMS.txt`**.

| Version | Date | Release Notes & Highlights |
| :--- | :--- | :--- |
| [**`v1.2.0`**](https://github.com/inamerchant/friday-merchant-studio/releases/tag/v1.2.0) *(Latest)* | 2027-01-01 | Connected **Lemo-Opuscar (99 film styles)**, **Cinetic & Cinetic Studio** launch film direction, and **Reel Factory Editor** (`tight_cut_analyzer.py` 10 ms RMS cuts + `>=85/100` rubric) via Master Auto-Router (`connected-ecosystems.md`) + full capability/workflow docs. |
| [`v1.1.0`](https://github.com/inamerchant/friday-merchant-studio/releases/tag/v1.1.0) | 2027-01-01 | Mode 7 `paper-cut-vox`, single-take energetic Hinglish female VO (`en-in-commercial-2`), `foley_audio_toolkit.py` (14 tactile paper/text/animation SFX + 112 BPM curiosity soundtrack), two-pass `-14.0 LUFS` single-track master, fast `-c:v copy` audio remux & video-link-first delivery. |
| [`v1.0.0`](https://github.com/inamerchant/friday-merchant-studio/releases/tag/v1.0.0) | 2027-01-01 | Universal agent support (Claude Code, Antigravity, Codex, ChatGPT, Cursor & more), hero redesign, `docs/SETUP.md`, `docs/PACKAGES.md`, `docs/RELEASING.md`, CI + automated release ZIP pipeline. |
| [`v0.3.0`](https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.3.0) | 2026-12-31 | 6 format-first modes, `scripts/analyze_url.py`, `antigravity-motion-grammar` blueprints, Tavily + `gpt-researcher`, Roman Hinglish subtitles, blocking QA Gate *(legacy draft `v3.1`)*. |
| [`v0.2.1`](https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.2.1) | 2026-12-30 | Added 3D WebGL UI motion mode with `@remotion/three` *(legacy draft `v2.1`)*. |
| [`v0.2.0`](https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.2.0) | 2026-12-30 | Added `apple-ui-viral` 3-layer depth sandwich, Step 0 auto-research & beat sheet, anti-slideshow physics, `config.json` & ChatCut stems *(legacy draft `v2.0`)*. |
| [`v0.1.1`](https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.1.1) | 2026-12-30 | Embedded `assets/demo-editorial-red.gif` live 9:16 preview in README. |
| [`v0.1.0`](https://github.com/inamerchant/friday-merchant-studio/releases/tag/v0.1.0) | 2026-12-30 | Initial skill release with 3 modes (`editorial-red`, `kinetic-captions`, `poetic-hindi`), DeepFilterNet 48kHz audio pipeline, MIT license. |

See [**`CHANGELOG.md`**](./CHANGELOG.md) for full details and [**`docs/RELEASING.md`**](./docs/RELEASING.md) for how new releases are published.

---

## Documentation

- [**Setup & Multi-Platform Guide (`docs/SETUP.md`)**](./docs/SETUP.md) — Claude Code, Antigravity, Codex, ChatGPT, Cursor, Windsurf, Gemini CLI, Copilot & OS setup
- [**Packages & Toolkits Inventory (`docs/PACKAGES.md`)**](./docs/PACKAGES.md) — Every runtime, npm package, `pip` package, companion repo & MCP server
- [**Release Policy & Automation (`docs/RELEASING.md`)**](./docs/RELEASING.md) — SemVer rules, release checklist & GitHub Actions bundler
- [**Contributing Guide (`CONTRIBUTING.md`)**](./CONTRIBUTING.md) — Adding formats, blueprints & validating locally
- [**Security Policy (`SECURITY.md`)**](./SECURITY.md) — Zero-secret rules & responsible disclosure

---

## Creator, Partner & Community

- **Co-Admin & Creator:** **Nooraalam Merchant** ([`@inamerchant`](https://github.com/inamerchant)) · [FyntiriX](https://fyntirix.com)
- **Co-Admin & Core Partner:** **Md Zahid** ([`@infy-z`](https://github.com/infy-z)) — Senior AI Engineer (Generative & Agentic AI) · Full-Stack Developer · SDET

### Creator Channels

- **Photography & Visual Storytelling:** [`@mdcreativepx.in`](https://www.instagram.com/mdcreativepx.in/)
- **Shayari & Storytelling:** [`@iamnmerchant`](https://www.instagram.com/iamnmerchant/)
- **YouTube:** *The Merchant Mindset*
- **Portfolio:** [nalammerchant.netlify.app](https://nalammerchant.netlify.app)

If this skill saves you hours or paid video credits, consider starring the repo, sharing it with fellow creators, or opening an [Issue](https://github.com/inamerchant/friday-merchant-studio/issues) with a format idea.

## License

Released under the [MIT License](./LICENSE) © 2026 N Alam Merchant. Companion open-source tools (such as `CharAI`, `Remotion`, `HyperFrames`, and `gpt-researcher`) keep their own respective licenses — see [`docs/PACKAGES.md`](./docs/PACKAGES.md).
