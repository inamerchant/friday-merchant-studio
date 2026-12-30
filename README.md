# Friday Merchant Studio

An agent skill for creating zero-footage, audio-synced 9:16 viral motion graphics videos in **Remotion** or **HyperFrames**, featuring mandatory AI voice cleanup, local background cutouts, and three signature visual modes.

## What It Does

- **Mandatory Audio Pipeline:** Converts raw voice recordings to 48 kHz mono WAV via `ffmpeg`, removes background noise with `deepFilter` (DeepFilterNet), normalizes loudness to `-14 LUFS`, trims silences (`>0.4s`), and layers subtle music beds (`-22 dB`) with transition SFX.
- **Zero-Footage Visual Pipeline:** Pulls stock photos (`pexafy`), animated Lottie vectors (`lottiefiles`), and covers/carousels (`canva`), then runs local `rembg` cutouts and `Pillow` grading before compositing at `1080x1920` (30fps or 60fps MP4).
- **Smart Tool Routing:** Routes prompt-only motion graphics to HyperFrames/Remotion, raw video/timeline edits to ChatCut Desktop, and Reels covers/thumbnails to Canva.
- **Optional Gemini API CLI Support:** Supports `gemini-api` for natural Hindi/English TTS, background music beds, custom images, and word-level transcription when authenticated.

## Demo Preview

Rendered in `editorial-red` mode (`9:16` vertical motion graphics, high-contrast B&W cutouts, and beat-synced kinetic typography):

![Editorial Red Demo Preview](./assets/demo-editorial-red.gif)

## 3 Signature Visual Modes

| Mode | Best For | Look & Motion |
| :--- | :--- | :--- |
| `editorial-red` | Documentary & explainers | Paper `#F4F1EA`, Ink Black `#0D0D0D`, Accent Red `#C8102E`, B&W cutouts with crimson rim detail, geometric frames, tight-tracked bold sans-serif hero punch words (0.8s–1.8s per scene). |
| `kinetic-captions` | High-retention Reels & Shorts | Bold white sans-serif with `#E11D48` keyword highlights, snappy spring entrances (`damping: 12, stiffness: 220`), directional motion blur, and stacked/tilted hero word clusters. |
| `poetic-hindi` | Shayari & storytelling | Warm parchment `#E8D7B9` to midnight indigo `#242842` gradients, minimalist `stroke-dashoffset` SVG line-art, `#B8252F` crimson accents, `#F2B84B` gold particles, and dual Hinglish + Devanagari captions (`Noto Serif Devanagari` / `Rozha One`). |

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
- **Optional MCP Servers:** Copy [`mcp_config.example.json`](./mcp_config.example.json) into your agent's MCP configuration (for example `<USER_HOME>/.gemini/config/mcp_config.json`) and authenticate each MCP server as needed (Pexafy, LottieFiles, Canva).
- **Optional Gemini API CLI:** Authenticate with `gemini-api auth login` for TTS, transcription, music beds, and custom image generation.

## Example Prompts

### 1. Editorial Red (Documentary / Explainer)
> Using `friday-merchant-studio` in `editorial-red` mode, turn `voiceover.m4a` into a 45-second 9:16 explainer video on why most startups fail in year one. Clean the audio first, pull documentary stock photos from Pexafy, cut out subjects with `rembg`, and render a 60fps MP4 with Remotion.

### 2. Kinetic Captions (High-Retention Reel)
> Use `friday-merchant-studio` in `kinetic-captions` mode to create a punchy 30-second vertical Reel from this script: "Stop overcomplicating your morning routine..." Generate clean voiceover with word-level timestamps, highlight action words in `#E11D48`, add subtle transition SFX, and export a 1080x1920 MP4 using HyperFrames.

### 3. Poetic Hindi (Shayari / Storytelling)
> Create a 40-second `poetic-hindi` video using `friday-merchant-studio` from my raw recording `shayari.wav`. Run the full noise-removal and `-14 LUFS` normalization pipeline, animate minimalist SVG line-art over parchment-to-indigo gradients, and sync dual Roman Hinglish + `Rozha One` Devanagari captions.

## License

[MIT](./LICENSE)
