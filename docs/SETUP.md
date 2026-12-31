# Setup Guide — Friday Merchant Studio (`v1.2.0`)

Complete, copy-paste setup instructions for running **Friday Merchant Studio** across **every major AI coding agent and chat platform**, plus local media prerequisites and verification steps.

---

## Table of Contents

1. [Platform-by-Platform Installation](#1-platform-by-platform-installation)
   - [Claude Code](#claude-code)
   - [Antigravity](#antigravity)
   - [OpenAI Codex CLI / OpenAI Codex](#openai-codex-cli--openai-codex)
   - [ChatGPT (Projects / Custom GPTs / Code Interpreter)](#chatgpt-projects--custom-gpts)
   - [Cursor](#cursor)
   - [Windsurf](#windsurf)
   - [Gemini CLI](#gemini-cli)
   - [GitHub Copilot](#github-copilot)
   - [OpenCode / Cline / Roo Code / Goose / Other Agents](#opencode--cline--roo-code--goose--other-agents)
   - [Manual / Offline Release ZIP Install](#manual--offline-release-zip-install)
2. [System Prerequisites (Windows & macOS/Linux)](#2-system-prerequisites-windows--macoslinux)
3. [Python & Node Media Dependencies](#3-python--node-media-dependencies)
4. [Optional Companion Skill Packs & Toolkits](#4-optional-companion-skill-packs--toolkits)
5. [Optional MCP Servers & API Keys (Zero Secrets)](#5-optional-mcp-servers--api-keys-zero-secrets)
6. [Verify Your Installation](#6-verify-your-installation)
7. [Updating to a New Release](#7-updating-to-a-new-release)
8. [Troubleshooting](#8-troubleshooting)

---

## 1. Platform-by-Platform Installation

> **Recommended for all CLI / IDE agents:** Use the open [`skills`](https://github.com/vercel-labs/skills) CLI so updates stay one command away.

```bash
# Project-local install (recommended — pinned with skills-lock.json)
npx skills add inamerchant/friday-merchant-studio

# Global install across all workspaces
npx skills add inamerchant/friday-merchant-studio -g
```

### Claude Code

**Option A — Skills CLI (Fastest):**
```bash
npx skills add inamerchant/friday-merchant-studio
```

**Option B — Manual Folder Install:**
Copy `.agents/skills/friday-merchant-studio/` into either:
- Project-local: `.claude/skills/friday-merchant-studio/`
- Global: `~/.claude/skills/friday-merchant-studio/`

**Option C — Plugin Manifest:**
This repo includes [`.claude-plugin/plugin.json`](../.claude-plugin/plugin.json) pointing directly at `./.agents/skills/friday-merchant-studio` for Claude Code plugin workflows.

---

### Antigravity

**Option A — Skills CLI:**
```bash
npx skills add inamerchant/friday-merchant-studio -g
```

**Option B — Manual Folder Install:**
Copy `.agents/skills/friday-merchant-studio/` into:
- Workspace: `.agents/skills/friday-merchant-studio/`
- Global (all workspaces): `~/.gemini/config/skills/friday-merchant-studio/`
  - Windows PowerShell: `%USERPROFILE%\.gemini\config\skills\friday-merchant-studio\`

Optional MCP endpoints: merge [`../mcp_config.example.json`](../mcp_config.example.json) into `~/.gemini/config/mcp_config.json` (never overwrite existing servers).

---

### OpenAI Codex CLI / OpenAI Codex

**Option A — Skills CLI:**
```bash
npx skills add inamerchant/friday-merchant-studio
```

**Option B — Repo / `AGENTS.md` Discovery:**
OpenAI Codex automatically reads the root [`../AGENTS.md`](../AGENTS.md), which routes straight to `.agents/skills/friday-merchant-studio/SKILL.md`. If installing into another project, copy `.agents/skills/friday-merchant-studio/` and add a 1-line pointer in that project's `AGENTS.md`.

---

### ChatGPT (Projects / Custom GPTs)

ChatGPT doesn't run `npx skills add` inside the web app, so use the **portable release bundle** for the cleanest experience:

1. Download **`friday-merchant-studio-v1.2.0.zip`** from the [Latest GitHub Release](https://github.com/inamerchant/friday-merchant-studio/releases/latest) and extract it (or download `SKILL.md` + `references/**/*.md`).
2. In **ChatGPT Projects** (or a **Custom GPT** → *Configure → Knowledge*), upload:
   - `.agents/skills/friday-merchant-studio/SKILL.md`
   - `.agents/skills/friday-merchant-studio/references/connected-ecosystems.md`
   - `.agents/skills/friday-merchant-studio/references/audio-foley-and-voice.md`
   - `.agents/skills/friday-merchant-studio/references/blueprints/antigravity-motion-grammar.md`
   - `.agents/skills/friday-merchant-studio/references/blueprints/antigravity-ref-1.md`
   - `.agents/skills/friday-merchant-studio/references/blueprints/antigravity-ref-2.md`
   - `.agents/skills/friday-merchant-studio/references/blueprints/antigravity-ref-3.md`
   - `docs/PACKAGES.md` *(optional reference)*
3. Paste this into **Project Instructions** (or Custom GPT **Instructions**):
   ```text
   Follow the attached friday-merchant-studio SKILL.md as your creative director and production specification.
   Before writing code or scripts:
   1. Run Step 0 trend research (if web search is enabled) and output a frame-exact beat sheet (0-2s hook -> 1.0-1.8s beats -> climax -> outro).
   2. Pick ONE format mode (beat-dump, poetic-hinglish, raw-to-final, editorial-3d, scrapbook-recap, charai, or paper-cut-vox). Never repeat templates or mix conflicting styles.
   3. Use Roman Hinglish subtitles with <= 0.15s sync guidance for Hindi/Hinglish storytelling.
   4. Default to 100% free local CPU/WebGL tooling (Remotion, HyperFrames, CharAI, FFmpeg, DeepFilterNet -14 LUFS, rembg, Pillow). Never recommend paid video generation unless explicitly approved.
   5. Generate runnable Remotion/HyperFrames/Python/FFmpeg commands and editable config.json so I can render locally, and walk through the 3-step Blocking Pre-Render QA Gate before declaring the video done.
   ```

> **Note:** Cloud ChatGPT handles scripting, research, beat sheets, `config.json`, Remotion/HyperFrames code, and FFmpeg commands; actual MP4 rendering and DeepFilterNet audio denoising run on your local machine (or inside Code Interpreter when applicable).

---

### Cursor

```bash
npx skills add inamerchant/friday-merchant-studio
```

Or copy `.agents/skills/friday-merchant-studio/SKILL.md` into `.cursor/rules/friday-merchant-studio.mdc` (with `alwaysApply: false` and a clear description) or keep the repo's `AGENTS.md` active.

---

### Windsurf

```bash
npx skills add inamerchant/friday-merchant-studio
```

Or place a concise pointer rule in `.windsurf/rules/friday-merchant-studio.md` referencing `.agents/skills/friday-merchant-studio/SKILL.md`.

---

### Gemini CLI

```bash
npx skills add inamerchant/friday-merchant-studio -g
```

Or copy `.agents/skills/friday-merchant-studio/` into `~/.gemini/skills/friday-merchant-studio/` and ensure your project references [`AGENTS.md`](../AGENTS.md) or `GEMINI.md`.

---

### GitHub Copilot

GitHub Copilot reads root [`AGENTS.md`](../AGENTS.md) automatically in compatible workspaces. You can also append a short pointer to `.github/copilot-instructions.md`:

```markdown
For video, Reel, motion-graphics, and storytelling tasks, follow `.agents/skills/friday-merchant-studio/SKILL.md`.
```

---

### OpenCode / Cline / Roo Code / Goose / Other Agents

Any assistant supporting the open [Agent Skills specification](https://agentskills.io/specification) or `AGENTS.md` can load this repository directly:

```bash
npx skills add inamerchant/friday-merchant-studio
```

Or copy `.agents/skills/friday-merchant-studio/` into that tool's skills folder and add [`AGENTS.md`](../AGENTS.md) to your project root.

---

### Manual / Offline Release ZIP Install

1. Go to [**Releases**](https://github.com/inamerchant/friday-merchant-studio/releases/latest).
2. Download `friday-merchant-studio-v1.2.0.zip` and `SHA256SUMS.txt`.
3. Verify checksum:
   - **macOS / Linux:** `sha256sum -c SHA256SUMS.txt` (or `shasum -a 256 -c SHA256SUMS.txt`)
   - **Windows PowerShell:** `Get-FileHash friday-merchant-studio-v1.2.0.zip -Algorithm SHA256`
4. Extract and copy `.agents/skills/friday-merchant-studio/` into your agent's skills directory.

---

## 2. System Prerequisites (Windows & macOS/Linux)

| Requirement | Minimum | Recommended | Notes |
| :--- | :--- | :--- | :--- |
| **Node.js** | `20+` | `22+ LTS` | Needed for Remotion, HyperFrames, `skills` CLI, and `CharAI`. |
| **Python** | `3.10+` | `3.11–3.13` | Use a dedicated venv for DeepFilterNet / `gpt-researcher` if wheels conflict. |
| **FFmpeg & FFprobe** | Latest stable | Latest stable | Must be on `PATH` (`ffmpeg` + `ffprobe`). |
| **Browser (Chromium / Edge / Chrome)** | Current | Current | Used by Remotion, HyperFrames, `CharAI`, and optional `yt-dlp` cookie fallback. |

**Windows (PowerShell via `winget`):**
```powershell
winget install OpenJS.NodeJS.LTS
winget install Gyan.FFmpeg
winget install Python.Python.3.12
```

**macOS (Homebrew):**
```bash
brew install node ffmpeg python@3.12
```

**Ubuntu / Debian:**
```bash
sudo apt update && sudo apt install -y ffmpeg python3 python3-venv python3-pip
# Install Node.js 22 LTS from nodejs.org or nvm
```

---

## 3. Python & Node Media Dependencies

### Python Media & Blueprint Stack

```bash
pip install -U yt-dlp rembg onnxruntime pillow
```

### Mandatory Voice Cleanup & Foley Mastering (`DeepFilterNet` + Two-Pass `-14.0 LUFS`)

Install in a dedicated virtual environment if your system Python is very new:

```bash
pip install deepfilternet numpy edge-tts
```

Standard audio mastering pipeline (see `references/audio-foley-and-voice.md` and `scripts/foley_audio_toolkit.py`):
```bash
ffmpeg -y -i input_audio -ar 48000 -ac 1 -c:a pcm_s16le vo_48k.wav
deepFilter vo_48k.wav -o cleaned/
# Writes cleaned/vo_48k_DeepFilterNet3.wav -> presence EQ + compression -> mix crisp 75Hz-6.8kHz foley + auto-ducked 112 BPM soundtrack
# Pre-mix to ONE stereo mix_master.wav via two-pass loudnorm (I=-14.0, TP=-1.2, LRA=7.0)
# Fast audio-only remux onto an approved video stream (zero re-render!):
ffmpeg -y -i approved_video.mp4 -i mix_master.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart -shortest output.mp4
```

### Remotion / 3D WebGL & HyperFrames

```bash
# Scaffold a Remotion project (when starting fresh)
npx --yes create-video@latest

# Add 3D WebGL support (match your remotion version)
npm install @remotion/three three @react-three/fiber @types/three

# HyperFrames CLI check
npx --yes hyperframes@latest --version
```

> **Integrated GPU / CPU Tip (Windows):** Add `Config.setChromiumOpenGlRenderer('angle')` inside `remotion.config.ts` when rendering `@remotion/three` scenes on laptops without a dedicated GPU.

For the full list of versions, optional research tools, and companion repositories, see [**`docs/PACKAGES.md`**](./PACKAGES.md).

---

## 4. Optional Companion Skill Packs & Toolkits

```bash
# Official Remotion agent skills
npx skills add remotion-dev/skills

# 64 HyperFrames / GSAP / Three.js specialist motion skills
npx skills add imMamdouhaboammar/motion-graphics-skills

# Local 2D cartoon animation & lip-sync engine (CharAI)
git clone https://github.com/riponcm/CharAI tools/CharAI

# Connected Launch Direction & 99 Film Style Ecosystems (see references/connected-ecosystems.md)
# Cinetic & Cinetic Studio (MIT — Launch Film Direction)
git clone --depth 1 --filter=blob:none --no-checkout https://github.com/Leonxlnx/cinetic.git
# Copy skills/cinetic and skills/cinetic-studio into .agents/skills/

# Lemo-Opuscar (Code: MIT / Docs: CC BY-NC 4.0 — 99 Code-Rendered Film Styles)
git clone --depth 1 --filter=blob:none --no-checkout https://github.com/lemomo-ai/lemo-opuscar.git
# Install plugin/skills/lemo-opuscar into .agents/skills/ (run upstream setup.sh when needed)

# Tight jump-cut analyzer (included built-in — 10 ms RMS envelope, click-free fades)
python .agents/skills/friday-merchant-studio/scripts/tight_cut_analyzer.py voice_48k.wav --out cuts.json
```

---

## 5. Optional MCP Servers & API Keys (Zero Secrets)

Copy [`../mcp_config.example.json`](../mcp_config.example.json) into your agent's MCP config file (for example `~/.gemini/config/mcp_config.json`) — it contains server URLs only, **zero secrets**:

```json
{
  "mcpServers": {
    "pexafy": {
      "serverUrl": "https://mcp.pexafy.com/mcp"
    },
    "lottiefiles": {
      "serverUrl": "https://mcp.lottiefiles.com/mcp"
    },
    "canva": {
      "serverUrl": "https://mcp.canva.com/mcp"
    }
  }
}
```

Optional environment variables (set in your shell or untracked `.env` — **never commit keys**):

| Variable | Purpose | Fallback if Unset |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | Optional Gemini Vision frame analysis in `analyze_url.py` & `gpt-researcher` LLM | `--extract-only` mode lets your agent inspect extracted frames directly |
| `TAVILY_API_KEY` | Optional Tavily web research in `gpt-researcher` | Automatic DuckDuckGo fallback |

---

## 6. Verify Your Installation

Run these quick checks:

```bash
node -v
python --version
ffmpeg -version
ffprobe -version
deepFilter --help
python -c "import rembg, PIL, onnxruntime; print('Media stack OK')"
yt-dlp --version
```

And if you cloned this repository, run the built-in validator:

```bash
python scripts/validate_repo.py
```

---

## 7. Updating to a New Release

```bash
# Via Skills CLI
npx skills update

# Or re-install pinned to latest
npx skills add inamerchant/friday-merchant-studio

# Or download the latest release ZIP from GitHub Releases
# https://github.com/inamerchant/friday-merchant-studio/releases/latest
```

Always review [`../CHANGELOG.md`](../CHANGELOG.md) when upgrading minor or major versions (`v1.0.0` → `v1.1.0` → `v2.0.0`).

---

## 8. Troubleshooting

- **`deepFilter` build/wheel error on Python 3.13/3.14:** Install Python 3.11 or 3.12 and create a dedicated `.venv-deepfilter` virtual environment for `deepfilternet`.
- **Instagram login wall on `analyze_url.py`:** Sign in to Instagram in Chrome or Edge — `analyze_url.py` automatically falls back to `--cookies-from-browser chrome` and then `edge`. Never commit exported cookie files.
- **Black screen or WebGL error in `@remotion/three`:** Confirm `Config.setChromiumOpenGlRenderer('angle')` is set in `remotion.config.ts`, animate with `useCurrentFrame()` (never `useFrame()`), and pass `layout="none"` to any `<Sequence>` inside `<ThreeCanvas>`.
- **Broken Devanagari characters in Hindi captions:** Switch subtitles to **Roman Hinglish** (the studio default) or explicitly embed `Noto Serif Devanagari` / `Rozha One`.
- **GitHub Releases ZIP missing a file:** Check [`docs/RELEASING.md`](./RELEASING.md) and run `python scripts/package_release.py` locally to verify the bundle contents.
