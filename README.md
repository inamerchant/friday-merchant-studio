# Friday Merchant Studio (v2.1)

An agent skill for creating zero-footage and 3D WebGL audio-synced 9:16 viral motion graphics videos in **Remotion** (`@remotion/three`) or **HyperFrames**, featuring mandatory Step 0 auto-research & viral beat-sheet planning, AI voice cleanup, local 3-layer depth cutouts, strict anti-slideshow motion physics, and five signature visual modes.

## What's New in v2.1

- **Mode E (`3d-ui-motion`) — Tier 1 3D UI & WebGL Motion Graphics:** Powered by `@remotion/three` (`<ThreeCanvas>`), React Three Fiber, and Three.js (`Config.setChromiumOpenGlRenderer('angle')` for smooth Windows WebGL rendering). Supports 3D floating smartphone/laptop mockups with orbital camera moves, 3D glassmorphism UI cards (`rotateX/Y/Z` flips + reflections), glowing 3D bar charts, rotating wireframe/textured globes, and depth particle fields—all deterministically driven by `useCurrentFrame()` (never `useFrame()`) with `layout="none"` on any `<Sequence>` inside `<ThreeCanvas>`.
- **Step 0 (v2.0+):** Smart Auto-Research (`tavily_search` / `tavily_research` for informational/tech/science/news topics; skipped for personal/locked scripts) + Viral Beat Sheet planning before coding.
- **Mode D (`apple-ui-viral`):** Studio `#F5F5F7` + `#E63946` crimson 3-layer depth sandwich, tilted floating UI cards, live typing comment/DM bars, and animated red SVG marker highlights.
- **Strict Motion Physics & Manual Editability:** Zero static frames (`>0.3s` freeze forbidden), full-bleed visuals, `stiffness: 260, damping: 16` springs, `config.json` editing, and multi-track export/import to **ChatCut Desktop**.

## What It Does

- **Mandatory Audio Pipeline:** Converts raw voice recordings to 48 kHz mono WAV via `ffmpeg`, removes background noise with `deepFilter` (DeepFilterNet), normalizes loudness to `-14 LUFS`, trims silences (`>0.4s`), and layers subtle music beds (`-22 dB`) with transition SFX.
- **Zero-Footage & 3D Visual Pipeline:** Pulls stock photos (`pexafy`), animated Lottie vectors (`lottiefiles`), and covers/carousels (`canva`), runs local `rembg` cutouts and `Pillow` grading, or builds real-time deterministic 3D scenes in `@remotion/three` before rendering at `1080x1920` (30fps or 60fps MP4).
- **Smart Tool Routing:** Routes 3D WebGL UI motion graphics to Remotion (`@remotion/three`), 2D motion graphics to HyperFrames or Remotion, raw footage/timeline edits to ChatCut Desktop, and Reels covers/thumbnails to Canva.
- **Optional Gemini API CLI Support:** Supports `gemini-api` for natural Hindi/English TTS, background music beds, custom images, and word-level transcription when authenticated.

## Demo Preview

Rendered in `editorial-red` mode (`9:16` vertical motion graphics, high-contrast B&W cutouts, and beat-synced kinetic typography):

![Editorial Red Demo Preview](./assets/demo-editorial-red.gif)

## 5 Signature Visual Modes

| Mode | Best For | Look & Motion |
| :--- | :--- | :--- |
| `editorial-red` | Documentary & explainers | Paper `#F4F1EA`, Ink Black `#0D0D0D`, Accent Red `#C8102E`, B&W cutouts with crimson rim detail, geometric frames, tight-tracked bold sans-serif hero punch words (0.8s–1.8s per scene). |
| `kinetic-captions` | High-retention Reels & Shorts | Bold white sans-serif with `#E11D48` keyword highlights, snappy spring entrances (`damping: 12, stiffness: 220`), directional motion blur, and stacked/tilted hero word clusters. |
| `poetic-hindi` | Shayari & storytelling | Warm parchment `#E8D7B9` to midnight indigo `#242842` gradients, minimalist `stroke-dashoffset` SVG line-art, `#B8252F` crimson accents, `#F2B84B` gold particles, and dual Hinglish + Devanagari captions (`Noto Serif Devanagari` / `Rozha One`). |
| `apple-ui-viral` | Tech, creator & SaaS viral explainers | Studio off-white `#F5F5F7`, Jet Black `#111111`, Crimson `#E63946`, pure white floating UI cards (`-6deg` to `+6deg`), 3-layer depth sandwich (`rembg` cutout over condensed black type), live comment/DM typing bars, and animated red SVG marker circles, underlines, and arrows. |
| `3d-ui-motion` | Product launches, 3D SaaS & science explainers | `@remotion/three` (`<ThreeCanvas>`) + React Three Fiber + Three.js: 3D smartphone/laptop mockups with orbital cameras, 3D glassmorphism UI card flips, glowing 3D bar charts, rotating wireframe globes, and particle fields driven by `useCurrentFrame()`. |

## Installation (1 Command)

Install directly into **Antigravity**, **Cursor**, **Claude Code**, or any compatible agent using the Skills CLI:

```bash
npx skills add inamerchant/friday-merchant-studio
```

To install globally across all projects:

```bash
npx skills add inamerchant/friday-merchant-studio -g
```

## Prerequisites

- **Node.js** (18+) with **Remotion** (`three`, `@react-three/fiber`, `@remotion/three`, `@types/three` for `3d-ui-motion`) or **HyperFrames**
- **FFmpeg** on `PATH` (`ffmpeg`)
- **DeepFilterNet** CLI (`deepFilter`) for mandatory AI voice noise removal
- **Python 3.10+** with `rembg`, `onnxruntime`, and `Pillow` for local cutouts and color grading
- **Optional MCP Servers:** Copy [`mcp_config.example.json`](./mcp_config.example.json) into your agent's MCP configuration (for example `<USER_HOME>/.gemini/config/mcp_config.json`) and authenticate each MCP server as needed (Pexafy, LottieFiles, Canva), plus Tavily (`tavily_search`) for Step 0 Auto-Research and **ChatCut Desktop** for multi-track timeline export.
- **Optional Gemini API CLI:** Authenticate with `gemini-api auth login` for TTS, transcription, music beds, and custom image generation.

## Example Prompts

### 1. Editorial Red (Documentary / Explainer)
> Using `friday-merchant-studio` in `editorial-red` mode, turn `voiceover.m4a` into a 45-second 9:16 explainer video on why most startups fail in year one. Run Step 0 research first, clean the audio, pull documentary stock photos from Pexafy, cut out subjects with `rembg`, and render a 60fps MP4 with Remotion.

### 2. Kinetic Captions (High-Retention Reel)
> Use `friday-merchant-studio` in `kinetic-captions` mode to create a punchy 30-second vertical Reel from this script: "Stop overcomplicating your morning routine..." Generate clean voiceover with word-level timestamps, highlight action words in `#E11D48`, add subtle transition SFX, and export a 1080x1920 MP4 using HyperFrames.

### 3. Poetic Hindi (Shayari / Storytelling)
> Create a 40-second `poetic-hindi` video using `friday-merchant-studio` from my raw recording `shayari.wav`. Run the full noise-removal and `-14 LUFS` normalization pipeline, animate minimalist SVG line-art over parchment-to-indigo gradients, and sync dual Roman Hinglish + `Rozha One` Devanagari captions.

### 4. Apple UI Viral (Tech / Creator Growth Explainer)
> Using `friday-merchant-studio` in `apple-ui-viral` mode, research 2026 short-form retention benchmarks via Step 0, plan a tight beat sheet, and build a 30-second 9:16 video with `#F5F5F7` studio lighting, a `rembg` cutout over condensed hero typography, tilted floating red chart & comment UI cards, animated hand-drawn marker highlights, and `config.json` + separate audio stems for ChatCut Desktop.

### 5. 3D UI Motion (WebGL Product Launch / Science Explainer)
> Using `friday-merchant-studio` in `3d-ui-motion` mode with `@remotion/three`, research 2026 AI edge-compute adoption via Step 0, then build a 25-second 9:16 WebGL Reel featuring a 3D floating smartphone mockup with orbital camera movement, 3D glassmorphism metric cards flipping in `useCurrentFrame()`, a rotating wireframe globe + glowing 3D bar chart, and editable `config.json` settings.

## License

[MIT](./LICENSE)
