# Friday Merchant Studio (v3.1)

**Visual Storytelling & Reference-Driven Studio** for creating high-retention 9:16 Reels, narrative films, and 2D/3D motion graphics with **100% free local CPU/WebGL rendering** (`@remotion/three` with `gl: "angle"`, **HyperFrames**, **CharAI**, `rembg`, and DeepFilterNet 48kHz `-14 LUFS` audio mastering).

Built for visual and emotional storytelling (`@mdcreativepx.in` · `@iamnmerchant` · `merchanox` · *The Merchant Mindset*), combining reference-link blueprint extraction, autonomous multi-source trend research, and a blocking Pre-Render QA Gate.

---

## What's New in v3.1

- **Format-First & Anti-Repetition Architecture:** Choose **one** dedicated format per story—never repeat the same dark-card template consecutively or mix conflicting visual styles.
- **Link-to-Style-Blueprint Analyzer ([`scripts/analyze_url.py`](./.agents/skills/friday-merchant-studio/scripts/analyze_url.py)):** Uses `yt-dlp` + FFmpeg to temporarily download any Instagram Reel, YouTube video, or YouTube Short into `.tmp_ref/<style_name>/`, sample up to 15 keyframes every 1.2s plus cut-rhythm & audio-pacing metadata, write a permanent blueprint under `references/blueprints/<style_name>.md`, and **immediately delete `.tmp_ref/<style_name>/`** so zero MP4s remain on disk.
- **`antigravity-motion-grammar` ([`references/blueprints/`](./.agents/skills/friday-merchant-studio/references/blueprints/antigravity-motion-grammar.md)):** Synthesized motion grammar from 3 analyzed Reels covering zero-gravity Z-depth & DOF, tactile paper/halftone mixed-media interrupts, 3 non-repetitive hook archetypes, and continuous micro-foley curves.
- **Autonomous Step 0 Self-Research:** Combines **Tavily** (`tavily_search` / `tavily_research`) and **`gpt-researcher`** before every project to evaluate current storytelling trends and decide between **Instagram trending audio** (`--no-bgm` / SFX-only export) vs. **voiceover**.
- **Roman Hinglish Subtitle Standard + Blocking Pre-Render QA Gate:** Defaults to clean Roman Hinglish captions (`<= 0.15s` sync tolerance), requiring 100% spelling/spacing proofreading, exact audio-caption sync verification, and 5-keyframe 9:16 safe-zone inspection before final MP4 export.

---

## 5 Core Reel Format Modes (+ 2D Cartoon Storytelling)

| Mode | Best For | Visual & Audio Approach |
| :--- | :--- | :--- |
| **`beat-dump`** | Monthly recaps, travel/street series, golden-hour sets | 10–12 curated hero shots or muted Reel clips, 1.2–1.8s cuts, 3-split retro frames / 4-square grids, silent or SFX-only (`--no-bgm`) for Instagram trending audio. |
| **`poetic-hinglish`** | Shayari, moody streets, sunsets, emotional storytelling | 2027 analog aesthetic: subtle 35mm film grain, letterbox framing, calm negative space, `Playfair Display` / `Cormorant Garamond` / thin typewriter fonts, Roman Hinglish captions, soft VO + minimal ambient underscore. Strictly NO neon particles or SaaS cards. |
| **`raw-to-final`** | Photography editing flex & lighting breakdowns | 0–2s finished hero hook first, then unedited raw shot, gear/location BTS, and graded reveal with shutter/whoosh SFX. |
| **`editorial-3d`** | Photography tips, myth-busting, tech/AI breakdowns | `@remotion/three` (`gl: "angle"`) 3D glass cards, tilted floating UI cards, hand-drawn red SVG markers, `rembg` 3-layer depth cutouts, and word-synced kinetic captions + punchy VO. |
| **`scrapbook-recap`** | Year-end recaps, milestones, *"Photos I didn't post"* | Tactile paper/polaroid page-flip transitions, minimal date/location stamps, warm nostalgia, SFX-only or subtle bed ready for trending audio. |
| **`charai`** *(Bonus 2D Mode)* | Parables, humorous skits, lip-sync explainers | Local Node-only 2D character animation & lip-sync via `CharAI`, exported to MP4 or transparent WebM/ProRes/PNG frames for HyperFrames/Remotion. |

---

## Connected Open-Source Toolkits (100% Free CPU / WebGL Stack)

- **`motion-graphics-skills` (HyperFrames + GSAP + Three.js):** 64 specialist motion, kinetic typography, safe-zone, and 3D sequence skills for HyperFrames (`npx hyperframes`).
- **`CharAI`:** Deterministic Node-only 2D character animation engine (`puppeteer-core` + Chrome/Edge + `ffmpeg`, zero GPU).
- **`gpt-researcher` + Tavily:** Autonomous multi-source deep research powered by environment variables (`GEMINI_API_KEY` and `TAVILY_API_KEY`, with DuckDuckGo fallback).
- **Audio & Image Pipeline:** `ffmpeg` + `deepFilter` (DeepFilterNet 48kHz mono WAV denoising + `-14 LUFS` loudness normalization), `rembg` (`onnxruntime`), `Pillow`, and **ChatCut Desktop** separated tracks + `config.json`.
- **100% Free Local Render by Default:** Never calls paid Runway, Kling, or cloud video-generation APIs unless explicitly approved.

---

## Demo Preview

Rendered in `editorial-red` mode (`9:16` vertical motion graphics, high-contrast cutouts, and beat-synced kinetic typography):

![Editorial Red Demo Preview](./assets/demo-editorial-red.gif)

---

## Installation

Install directly into **Antigravity**, **Cursor**, **Claude Code**, or any compatible agent using the Skills CLI:

```bash
npx skills add inamerchant/friday-merchant-studio
```

To install globally across all projects (syncs to `~/.agents/skills/` and `~/.gemini/config/skills/`):

```bash
npx skills add inamerchant/friday-merchant-studio -g
```

### Reference Blueprint Analyzer Usage

```bash
pip install -U yt-dlp
python .agents/skills/friday-merchant-studio/scripts/analyze_url.py "<video_url>" "<style_name>"
```

- Automatically cleans up `.tmp_ref/<style_name>/` immediately after saving `references/blueprints/<style_name>.md`.
- Supports `--extract-only` (inspect extracted keyframes before cleaning up with `--cleanup-only <style_name>`).

## Prerequisites

- **Node.js** (20+) with **Remotion** (`@remotion/three`, `three`) or **HyperFrames** (`npx hyperframes`)
- **FFmpeg / FFprobe** on `PATH` (`ffmpeg`, `ffprobe`)
- **DeepFilterNet** CLI (`deepFilter`) for mandatory 48kHz voiceover denoising
- **Python 3.10+** with `yt-dlp`, `rembg`, `onnxruntime`, and `Pillow`
- **Optional MCP Servers:** Copy [`mcp_config.example.json`](./mcp_config.example.json) into `~/.gemini/config/mcp_config.json` and authenticate each MCP server (Pexafy, LottieFiles, Canva), plus Tavily and **ChatCut Desktop** for multi-track timeline export.

## License

[MIT](./LICENSE)
