# Packages, Toolkits & Dependencies (`v1.2.0`)

Complete inventory of every **release package**, **system binary**, **npm/Node package**, **Python `pip` package**, **companion open-source repository**, and **optional MCP server** used with **Friday Merchant Studio**.

> **Distribution Note:** `friday-merchant-studio` is distributed via **`npx skills add inamerchant/friday-merchant-studio`**, **Git clone**, and **versioned GitHub Release `.zip` archives** (with `SHA256SUMS.txt`). It is **not** published as a standalone npm or PyPI library.

---

## 1. Release Package (Official Artifact)

| Artifact | Download / Install | Notes |
| :--- | :--- | :--- |
| **`friday-merchant-studio` skill** | `npx skills add inamerchant/friday-merchant-studio` | Primary install method for Claude Code, Antigravity, Codex, Cursor, Windsurf, Gemini CLI & compatible agents. |
| **`friday-merchant-studio-v1.2.0.zip`** | [GitHub Releases](https://github.com/inamerchant/friday-merchant-studio/releases/latest) | Self-contained portable package containing `.agents/skills/friday-merchant-studio/` (incl. `connected-ecosystems.md`, `tight_cut_analyzer.py`, `foley_audio_toolkit.py` & `audio-foley-and-voice.md`), `AGENTS.md`, `.claude-plugin/plugin.json`, `docs/`, `mcp_config.example.json`, `VERSION`, `CHANGELOG.md`, and `LICENSE`. |
| **`SHA256SUMS.txt`** | Attached to every GitHub Release | Checksum verification file for release integrity. |

---

## 2. Core System Binaries

| Binary | Requirement | Install (Windows) | Install (macOS) | Used For |
| :--- | :--- | :--- | :--- | :--- |
| **Node.js** | `20+` (`22+ LTS` recommended) | `winget install OpenJS.NodeJS.LTS` | `brew install node` | Remotion, HyperFrames, `skills` CLI, `CharAI` |
| **Python** | `3.10+` | `winget install Python.Python.3.12` | `brew install python@3.12` | `analyze_url.py`, DeepFilterNet, `rembg`, `Pillow`, `gpt-researcher` |
| **FFmpeg / FFprobe** | Current stable on `PATH` | `winget install Gyan.FFmpeg` | `brew install ffmpeg` | Audio conversion, `-14 LUFS` mastering, keyframe extraction, scene-cut detection, GIF/MP4 encoding |
| **Chrome / Edge / Chromium** | Current | Pre-installed / official installer | `brew install --cask google-chrome` | Headless WebGL/DOM rendering (`Remotion`, `HyperFrames`, `CharAI`) & optional `yt-dlp` cookie fallback |

---

## 3. Node / npm Packages

| Package | Required / Optional | Verified Studio Version | Role |
| :--- | :--- | :--- | :--- |
| `skills` (`npx skills`) | Recommended | Latest via `npx` | Cross-agent skill installer & updater (`vercel-labs/skills`) |
| `hyperframes` (`npx hyperframes`) | Optional (recommended) | Latest via `npx` | HTML/CSS/GSAP/Three.js video rendering engine |
| `remotion` | Optional (recommended) | `4.0.553` *(tested)* | Programmatic React video engine |
| `@remotion/cli` | With Remotion | `4.0.553` *(tested)* | Remotion Studio preview & CLI render |
| `@remotion/three` | For `editorial-3d` / 3D | `^4.0.553` *(tested)* | `<ThreeCanvas>` integration with ANGLE WebGL |
| `@react-three/fiber` | With `@remotion/three` | `^9.8.2` *(tested)* | React renderer for Three.js |
| `three` / `@types/three` | With `@remotion/three` | `^0.188.0` *(tested)* | 3D WebGL scene graph, glass cards, mockups & lights |
| `react` / `react-dom` | With Remotion | `19.3.1` *(tested)* | UI runtime for Remotion compositions |
| `puppeteer-core` | With `CharAI` | `^26.3.0` *(tested)* | Drives local Chrome/Edge for deterministic 2D character rendering |

> Versions marked *(tested)* reflect a verified local studio configuration — always check upstream releases when upgrading major versions.

---

## 4. Python Packages (`pip`)

| Package | Required / Optional | CLI / Import | Role |
| :--- | :--- | :--- | :--- |
| `yt-dlp` | Recommended | `yt-dlp` | Temporary download of reference Instagram Reels, YouTube & Shorts inside `scripts/analyze_url.py` |
| `deepfilternet` | Mandatory for VO | `deepFilter` | Neural 48kHz voice noise removal (`*_DeepFilterNet3.wav`) before `-14.0 LUFS` mastering |
| `edge-tts` | Optional (offline TTS fallback) | `edge_tts` | Neural Hinglish/Hindi fallback voices (`hi-IN-SwaraNeural`, `en-IN-NeerjaExpressiveNeural`, `hi-IN-MadhurNeural`) |
| `rembg` | Recommended | `import rembg` | Local background-removal cutouts for depth-sandwich compositing |
| `onnxruntime` | With `rembg` | `import onnxruntime` | CPU inference runtime for `rembg` |
| `Pillow` | Recommended | `import PIL` | Color grading, duotones, framing, and image prep |
| `gpt-researcher` | Optional | `GPTResearcher` | Autonomous multi-source Step 0 research |
| `langchain-google-genai` | With `gpt-researcher` | `import langchain_google_genai` | Gemini LLM / embedding adapter for `gpt-researcher` |
| `faster-whisper` | Optional | `faster_whisper` | High-accuracy local speech-to-text / word timestamps |
| `numpy` / `opencv-python` | Optional | `cv2`, `numpy` | Lightweight programmatic 2.5D rendering |

---

## 5. Companion Open-Source Repositories & Skill Packs

| Repository | License / Note | Install / Source | What It Adds |
| :--- | :--- | :--- | :--- |
| [`imMamdouhaboammar/motion-graphics-skills`](https://github.com/imMamdouhaboammar/motion-graphics-skills) | Check upstream repo | `npx skills add imMamdouhaboammar/motion-graphics-skills` | 64 specialist HyperFrames, GSAP, Three.js, kinetic typography, safe-zone & sound skills |
| [`remotion-dev/skills`](https://github.com/remotion-dev/skills) | Check upstream repo | `npx skills add remotion-dev/skills` | Official Remotion agent skills (markup, captions, render, maps, studio) |
| [`riponcm/CharAI`](https://github.com/riponcm/CharAI) | Apache-2.0 AND CC-BY-4.0 | `git clone https://github.com/riponcm/CharAI tools/CharAI` | Deterministic Node-only 2D cartoon character & lip-sync engine (zero GPU) |
| [`assafelovic/gpt-researcher`](https://github.com/assafelovic/gpt-researcher) | Check upstream repo | `pip install gpt-researcher` | Autonomous web/local deep research agent for Step 0 trend & fact briefs |
| [`vercel-labs/skills`](https://github.com/vercel-labs/skills) | Check upstream repo | `npx skills` | Open CLI to install & lock agent skills across coding agents |
| [`lemomo-ai/lemo-opuscar`](https://github.com/lemomo-ai/lemo-opuscar) | Code: MIT · Docs: CC BY-NC 4.0 | Sparse clone / upstream plugin | **99 code-rendered film styles** routed by family via `connected-ecosystems.md` |
| [`Leonxlnx/cinetic`](https://github.com/Leonxlnx/cinetic) | **MIT** | Copy `skills/cinetic` & `skills/cinetic-studio` | Launch film & visual article direction (`BRIEF`→`BEATS`, Join Test, Polish Loop, Remotion kit) |
| [`mareFernando03/reels-factory`](https://github.com/mareFernando03/reels-factory) | **MIT** | Restructured into `reel-factory-editor` | Beat-accurate HyperFrames editing, face-aware titles & QA rubric |
| [`ashkanRmk/reel-factory`](https://github.com/ashkanRmk/reel-factory) | **MIT** | Restructured into `reel-factory-editor` | Multi-role editorial orchestration, `>=85/100` critique gate & repackage-only updates |
| [`dariusmora468/reel-editor-skill`](https://github.com/dariusmora468/reel-editor-skill) | **MIT** | Restructured into `tight_cut_analyzer.py` | 10 ms RMS tight jump-cutting, last-good-take selection & B-roll lead timing |

*All companion tools remain governed by their own respective upstream licenses.*

---

## 6. Optional MCP Servers & External CLIs

| Integration | Endpoint / CLI | Purpose | Auth Required? |
| :--- | :--- | :--- | :--- |
| **Pexafy MCP** | `https://mcp.pexafy.com/mcp` | Free stock photo search | Yes (account / OAuth) |
| **LottieFiles MCP** | `https://mcp.lottiefiles.com/mcp` | Animated Lottie vector accents | Yes (account / OAuth) |
| **Canva MCP** | `https://mcp.canva.com/mcp` | 9:16 Reels covers, thumbnails & carousels | Yes (OAuth) |
| **Tavily MCP** | Plugin / `TAVILY_API_KEY` | Live web search & trend research | Yes (`TAVILY_API_KEY`) |
| **ChatCut Desktop MCP** | Local desktop app MCP | Editable multi-track timelines & XML/DRP export | Local app |
| **Gemini API CLI** *(optional)* | `gemini-api` | Single-take energetic Hinglish female TTS (`gemini-3.8-flash-lite-tts`, `en-in-commercial-2`), optional music, image & timestamp analysis/transcription | Yes (`gemini-api auth login` or `GEMINI_API_KEY`) |

> **Cost Guardrail:** Never invoke paid cloud video generation (Runway, Kling, `gemini-api video`, etc.) without explicit user approval. Default to 100% free local CPU/WebGL rendering.

---

## 7. Security & Zero-Secret Policy

- `mcp_config.example.json` ships server URLs **only**.
- Never commit `.env`, API keys, OAuth tokens (`mcp_oauth_tokens.json`), cookie exports, or private media folders (`2026-photos/`, `.tmp_ref/`).
- Automated checks in [`scripts/validate_repo.py`](../scripts/validate_repo.py) run on every push and release tag via GitHub Actions.
