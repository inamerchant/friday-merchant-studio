# Friday Merchant Studio (v2.0)

An agent skill for creating zero-footage, audio-synced 9:16 viral motion graphics videos in **Remotion** or **HyperFrames**, featuring mandatory Step 0 auto-research & viral beat-sheet planning, AI voice cleanup, local 3-layer depth cutouts, strict anti-slideshow motion physics, and four signature visual modes.

## What's New in v2.0

- **Step 0: Smart Auto-Research & Viral Beat Sheet:** Automatically runs `tavily_search` / `tavily_research` to gather 3–5 verified facts/numbers for informational, science, tech, business, or news topics (skipping search for personal shayari, photo recaps, or locked user scripts), then builds a tight beat sheet (**0–2.5s Scroll-Stop Hook → UI/Visual Metaphor Beats every 1.0–1.5s → Climax → Clear CTA/Outro**) before coding.
- **Mode D (`apple-ui-viral`):** Studio off-white `#F5F5F7` + `#E63946` crimson 3-layer depth sandwich (giant condensed hero text behind `rembg` cutouts, tilted floating UI cards, animated charts, live DM/comment bars, and animated hand-drawn red SVG marker circles/underlines/arrows).
- **Strict Motion Physics & Anti-Slideshow Rules:** Zero static frames (`>0.3s` freeze forbidden), full-bleed edge-to-edge visuals for photo/recap videos, continuous subtle push-in (`1.0 → 1.06`), snappy springs (`stiffness: 260, damping: 16`), directional motion blur, and layered SFX (UI pop, whoosh, marker scribble, keyboard typing, shutter click).
- **Manual Editability:** Exports editable text, timings, and colors in `config.json`, supports live preview, and supports exporting/importing separate video, caption, music, and SFX tracks into **ChatCut Desktop** for manual timeline tweaking.

## What It Does

- **Mandatory Audio Pipeline:** Converts raw voice recordings to 48 kHz mono WAV via `ffmpeg`, removes background noise with `deepFilter` (DeepFilterNet), normalizes loudness to `-14 LUFS`, trims silences (`>0.4s`), and layers subtle music beds (`-22 dB`) with transition SFX.
- **Zero-Footage Visual Pipeline:** Pulls stock photos (`pexafy`), animated Lottie vectors (`lottiefiles`), and covers/carousels (`canva`), then runs local `rembg` cutouts and `Pillow` grading before compositing at `1080x1920` (30fps or 60fps MP4).
- **Smart Tool Routing:** Routes prompt-only motion graphics to HyperFrames/Remotion, raw video/timeline edits to ChatCut Desktop, and Reels covers/thumbnails to Canva.
- **Optional Gemini API CLI Support:** Supports `gemini-api` for natural Hindi/English TTS, background music beds, custom images, and word-level transcription when authenticated.

## Demo Preview

Rendered in `editorial-red` mode (`9:16` vertical motion graphics, high-contrast B&W cutouts, and beat-synced kinetic typography):

![Editorial Red Demo Preview](./assets/demo-editorial-red.gif)

## 4 Signature Visual Modes

| Mode | Best For | Look & Motion |
| :--- | :--- | :--- |
| `editorial-red` | Documentary & explainers | Paper `#F4F1EA`, Ink Black `#0D0D0D`, Accent Red `#C8102E`, B&W cutouts with crimson rim detail, geometric frames, tight-tracked bold sans-serif hero punch words (0.8s–1.8s per scene). |
| `kinetic-captions` | High-retention Reels & Shorts | Bold white sans-serif with `#E11D48` keyword highlights, snappy spring entrances (`damping: 12, stiffness: 220`), directional motion blur, and stacked/tilted hero word clusters. |
| `poetic-hindi` | Shayari & storytelling | Warm parchment `#E8D7B9` to midnight indigo `#242842` gradients, minimalist `stroke-dashoffset` SVG line-art, `#B8252F` crimson accents, `#F2B84B` gold particles, and dual Hinglish + Devanagari captions (`Noto Serif Devanagari` / `Rozha One`). |
| `apple-ui-viral` | Tech, creator & SaaS viral explainers | Studio off-white `#F5F5F7`, Jet Black `#111111`, Crimson `#E63946`, pure white floating UI cards (`-6deg` to `+6deg`), 3-layer depth sandwich (`rembg` cutout over condensed black type), live comment/DM typing bars, and animated red SVG marker circles, underlines, and arrows. |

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

- **Node.js** (18+) with **Remotion** or **HyperFrames**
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

## License

[MIT](./LICENSE)
