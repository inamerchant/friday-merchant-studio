---
name: friday-merchant-studio
description: Visual Storytelling & Reference-Driven Studio (v1.0.0) for Nooraalam Merchant (@mdcreativepx.in / @iamnmerchant / merchanox). Compatible with Claude Code, Antigravity, OpenAI Codex, ChatGPT, Cursor, Windsurf, Gemini CLI, and more. Combines yt-dlp + FFmpeg reference blueprint extraction, autonomous Tavily + gpt-researcher trend research, 6 non-repetitive story formats (beat-dump, poetic-hinglish, raw-to-final, editorial-3d, scrapbook-recap, charai), Roman Hinglish subtitles, DeepFilterNet 48kHz (-14 LUFS), 100% free local CPU/WebGL rendering, ChatCut tracks + config.json, and a blocking Pre-Render QA Gate.
---

# Friday Merchant Studio — Visual Storytelling & Reference-Driven Studio (v1.0.0)

> **Cross-Platform Release:** Runs on **Claude Code**, **Antigravity**, **OpenAI Codex CLI**, **ChatGPT** (Projects / Custom GPTs), **Cursor**, **Windsurf**, **Gemini CLI**, **GitHub Copilot**, **OpenCode**, **Cline / Roo Code**, and any Agent Skills-compatible assistant. *(Standardized SemVer release consolidating legacy draft spec `v3.1`.)*

## 1. Creator Brand & Creative Identity (Mandatory Context)
- **Creator:** Nooraalam Merchant
  - `@mdcreativepx.in` — Photographer & Visual Storyteller
  - `@iamnmerchant` — Shayari & Storytelling
  - `merchanox` — Cinematic Shorts
  - YouTube: **The Merchant Mindset**
- **Core Niche:** Visual storytelling + emotional/narrative storytelling (**NOT** generic corporate or SaaS ads).
- **Signature Aesthetic:** Moody cinematic warmth, golden-hour light, subtle 35mm film grain, editorial negative space, 3-split retro frames, 4-square montage grids, and refined typography (`Playfair Display`, `Cormorant Garamond`, thin cream/white typewriter fonts, plus clean bold kinetic captions when the format calls for it).
- **Subtitles & Language Rule:** For Hindi/Hinglish storytelling Reels, default to clean **Roman Hinglish subtitles** (prevents Devanagari font rendering glitches) with exact word-to-audio sync (`<= 0.15s` tolerance, zero merged words).
- **Media Quality Gate:** When pulling from `2026-photos/`, local folders, or `@mdcreativepx.in`, prioritize highest-performing cinematic shots (portraits, golden-hour skies, heritage/streets, lakes, and muted B-roll from top Reels by Views/Likes/Shares). Visually inspect every asset and **strictly REJECT** dull, blurry, cluttered, or random macro-leaf filler.
- **Local Laptop & Cost Guardrails:** Windows integrated GPU (no dedicated GPU) — default to **100% free local CPU/WebGL renders** (`@remotion/three` with `gl: "angle"`, HyperFrames, Remotion, `CharAI`, `rembg`, `Pillow`, DeepFilterNet 48kHz WAV `-14 LUFS`, ChatCut separated tracks). **NEVER** spend paid Runway, Kling, or cloud video credits unless explicitly approved by the user.
- **Zero Secrets / PII:** Never store API keys, tokens, or private PII inside skill files, configs, or rendered code.
- **Output Standard:** Default `1080x1920` (9:16), `30fps` or `60fps` MP4. Never use watermarked stock clips or generic slideshow fades.

---

## 2. Step 0: Reference Blueprint + Autonomous Self-Research (MANDATORY — RUN FIRST)

### A. Reference Video Analyzer (`yt-dlp` + FFmpeg)
When the user supplies a reference video URL (Instagram Reel, YouTube, or YouTube Shorts):
1. Run:
   ```powershell
   python .agents/skills/friday-merchant-studio/scripts/analyze_url.py "<video_url>" "<style_name>"
   ```
   (Use `--extract-only` if you want to visually inspect the sampled PNG/JPG frames in `.tmp_ref/<style_name>/frames/` directly with `read_file`, then write/refine the blueprint and run `--cleanup-only <style_name>`.)
2. The script temporarily downloads into `.tmp_ref/<style_name>/video.mp4` (auto-falling back to `--cookies-from-browser chrome` or `edge` for Instagram login walls), extracts up to **15 keyframes every 1.2s** plus FFprobe/scene-cut/audio-pacing metadata, saves a permanent **Style Blueprint** at `references/blueprints/<style_name>.md` covering:
   - Hook (0–2s)
   - Cut rhythm & pacing
   - 2D / 3D / cartoon motion language
   - Typography hierarchy
   - Caption style & sync pattern
   - Color, lighting mood & grain
   - Audio / SFX curve
   - **Strict Originality Rule:** Copy **structure, pacing, lighting feel, and motion grammar ONLY** — never copy original footage, scripts, or content.
3. `.tmp_ref/<style_name>/` is **deleted automatically** immediately after saving the blueprint so zero MP4s bloat disk or GitHub (`.tmp_ref/` is also in `.gitignore`).

### B. Autonomous Self-Research (Before EVERY Project)
Before scripting or building any new Reel or blueprint, combine **Tavily** (`tavily_search` / `tavily_research`) AND **`gpt-researcher`** (`.venv-researcher\Scripts\python.exe tools/gpt-researcher/run_research.py`) to autonomously research:
1. Current trending **visual storytelling, cinematic photography, and narrative Reels** pacing, hooks, transitions, and typography styles for Merchant's niche (plus 3–5 verified facts/numbers if the topic is educational/tech/informational).
2. Whether the concept fits better with **Instagram trending audio (silent or SFX-only `--no-bgm` export)** OR **Hinglish/English voiceover**.
3. Synthesize both **(a) pasted reference link blueprints** (`references/blueprints/`) and **(b) live trend research** into a frame-exact Beat Sheet before coding:
   - **0.0–2.0s Instant Scroll-Stop Hook** → **Core Visual / Narrative Beats (1.0–1.8s pacing)** → **Climax / Reveal** → **Clean Outro / Loop**.

---

## 3. Format-First & Anti-Repetition Architecture (Choose ONE Mode)
**STRICT ANTI-REPETITION RULE:** **NEVER** reuse the same dark card + particles template across consecutive videos, and **NEVER** mix conflicting visual styles into one cluttered video. Pick **ONE** format per story based on `references/blueprints/` and live research:

### Mode 1 — `beat-dump` (Beat-Synced Photo Dump / Infinite Zoom-Out)
- **Best for:** Monthly recaps, travel/street series, golden-hour sets, 3-split retro frames & 4-square montage grids.
- **Visuals:** 10–12 curated hero photos or muted top Reel B-roll clips, `1.2–1.8s` fast cuts, clean full-bleed or retro editorial grid framing, subtle camera push/zoom-out, zero heavy text clutter.
- **Audio:** Export **silent OR subtle SFX-only (`--no-bgm`)** by default so Merchant can attach a trending Instagram song inside Reels for maximum reach.

### Mode 2 — `poetic-hinglish` (Quiet Poetic Film / 2027 Analog Aesthetic)
- **Best for:** `@iamnmerchant` shayari, moody streets, sunsets, emotional storytelling.
- **Visuals:** Subtle 35mm film grain, editorial framing / letterbox, calm negative space, warm/moody color consistency, `Playfair Display` / `Cormorant Garamond` / thin cream-white typewriter typography, and clean **Roman Hinglish** subtitles.
- **Strict Exclusions:** **STRICTLY NO** neon particles, **NO** floating SaaS UI cards, **NO** aggressive motion blur.
- **Audio:** Soft, natural Hinglish/Hindi/Urdu voiceover + minimal ambient/piano underscore.

### Mode 3 — `raw-to-final` (Before/After & BTS Process Reveal)
- **Best for:** `@mdcreativepx.in` editing flex, lighting breakdowns, *"The Tool, The Fuel, The Work"*.
- **Visuals:** Open **immediately (`00:00–00:02`)** on the finished hero shot as the hook, then reveal raw/unedited frame, gear/location BTS, and final graded reveal.
- **Audio:** Crisp camera shutter / whoosh SFX + beat-synced cuts (voiceover optional).

### Mode 4 — `editorial-3d` (High-Retention 3D Motion Explainer)
- **Best for:** Photography tips, myth-busting, tech/AI breakdowns, *The Merchant Mindset* opinion Reels.
- **Visuals:**
  - `@remotion/three` (`<ThreeCanvas>`) 3D glass cards and device mockups (`Config.setChromiumOpenGlRenderer('angle')` in `remotion.config.ts`).
  - Floating editorial UI cards, hand-drawn red SVG marker circles/underlines (`stroke-dashoffset`), `rembg` depth cutouts (preserve grayscale highlight detail or subtle crimson rim outline — never crush silhouettes to flat black).
  - Large high-contrast word-synced kinetic captions (~1.4× larger inside the mobile 9:16 safe zone).
- **Strict Remotion Three Rules:** Animate deterministically with `useCurrentFrame()` (**NEVER** `useFrame()`), always pass `layout="none"` to any `<Sequence>` inside `<ThreeCanvas>`, and keep zero unintended static freezes.
- **Audio:** Punchy Hinglish or English voiceover + rising cinematic BGM (`-22 dB` under voice) + crisp UI/whoosh/marker SFX hits.

### Mode 5 — `scrapbook-recap` (Scrapbook / Polaroid Page-Flip)
- **Best for:** Year-end recaps, milestones, *"Photos I didn't post"*.
- **Visuals:** Tactile paper/polaroid page-flip transitions, clean minimal date/location stamps, warm nostalgia, zero SaaS/tech clutter.
- **Audio:** Clean SFX-only (paper flip / shutter) or subtle nostalgic bed ready for Instagram trending audio (`--no-bgm` supported).

### Mode 6 — `charai` (2D Cartoon & Character Storytelling)
- **Best for:** Illustrated parables, humorous skits, animated explainers, and lip-sync character Reels.
- **Visuals:** Driven via `tools/CharAI` (`.char` scripts checked with `node tools/check.cjs`, visually inspected via `node tools/sheet.cjs`, rendered locally to MP4 or transparent WebM/ProRes/PNG frames to composite in HyperFrames/Remotion).

---

## 4. Mandatory Retention & Hook Rules (2026–2027 Reels Standard)
- **0–2s Instant Hook:** **NEVER** open with a 4–5 second static loading screen or logo card. Start immediately at `00:00` with the strongest visual frame, human/subject presence, or sharp visual transition.
- **Zero Dead Zones:** **NEVER** hold a static text-only card for more than `2.0–2.5` seconds mid-video. Keep frames alive with subtle motion (`1.0 → 1.06` drift/push), spring physics (`stiffness: 260, damping: 16` where appropriate), and tight beat cuts.

### Anti-Gravity Motion Grammar (Distilled from Reference Blueprints)
Apply these verified techniques from `references/blueprints/antigravity-motion-grammar.md` (`antigravity-ref-1`..`3`) using CPU/WebGL local tools:
- **Zero-Gravity Z-Depth & DOF:** Float props, cards, and cutouts on separate Z-planes with soft shadows (`0 20px 50px rgba(0,0,0,0.18)`), shallow depth-of-field edge blur, and continuous orbital/dolly sweeps instead of static slides.
- **Tactile Mixed-Media Interrupts:** Break digital perfection with curling/crumpled paper cutouts dropped inline inside sentences (`ref-2`), hand-drawn marker strokes (`ref-1`), halftone dot corner vignettes (`ref-1`), and warm Kodachrome/35mm depth (`ref-3`).
- **3 Non-Repetitive Hook & Layout Archetypes:** Rotate across (a) **Tactile Flat-Lay Orbit + Letterbox Sweep** (`ref-1`), (b) **60fps Light ↔ Deep-Plum Canvas Flip + Inline Pill/Paper Insert** (`ref-2`), and (c) **9:16 Comment-Reply Header + Tall Condensed Title + 4-Card Fanned Deck** (`ref-3`).
- **Audio Continuity & Micro-Foley:** Keep forward energy (`-14` to `-17 dB` range, zero accidental silences — only deliberate 1-beat pre-drop pauses) layered with shutter clicks, paper crinkles, marker scribbles, UI pops, and soft air whooshes.

---

## 5. Tool Routing & Connected Open-Source Toolkits (CPU / Free Local Stack)
- **Zero-footage / Motion Graphics & 3D WebGL:** Use **Remotion** (`@remotion/three` with `gl: "angle"` for 3D) or **HyperFrames** (`npx hyperframes`), paired with `rembg` (`onnxruntime`) cutouts and `Pillow` color-grading/grain treatments.
- **`motion-graphics-skills` (HyperFrames + GSAP + Three.js):** 64 specialist skills in `.agents/skills/` (including `motion-director`, `motion-design`, `canonical-motion-moves`, `title-sequence-3d`, `liquid-glass-25d`, `beat-sheet-director`, `safe-zone-qa`, `vox-explainer`, `paper-cut-motion`, `sfx-picker`, `gsap-*`) for kinetic typography, 2D/2.5D/3D sequences, and HyperFrames rendering.
- **`CharAI` (`tools/CharAI`, skill `charai`):** Local Node-only 2D character animation & lip-sync engine (`puppeteer-core` + Chrome/Edge + `ffmpeg`, zero GPU).
- **`gpt-researcher` + Tavily (`tools/gpt-researcher/run_research.py` + `.venv-researcher`):** Autonomous multi-source research alongside `tavily_search` / `tavily_research`, reading `GEMINI_API_KEY` and `TAVILY_API_KEY` from env vars only (DuckDuckGo fallback if `TAVILY_API_KEY` is unset in shell).
- **Raw Footage / Timeline Editing:** Use **ChatCut Desktop** MCP server for real multi-track timelines (`export` 1080p MP4 locally or XML/DRP).
- **Covers, Thumbnails & Carousels:** Use **Canva** MCP (`canva_canva` / `canva`).
- **Free Stock & Vectors:** Use `pexafy` for stock photos and `lottiefiles` for vector accents.
- **Optional Gemini API CLI (`gemini-api` when authenticated):** `tts`/`voices`, `music` (`-22 dB` bed), `image` (when stock lacks a match), `transcribe` (word timestamps). *Never* call paid video generation (`gemini-api video`, Runway, Kling) without explicit user approval.

---

## 6. Mandatory Audio Pipeline (When Voiceover Is Used — NEVER SKIP)
1. Convert to 48kHz mono WAV:
   `ffmpeg -y -i input_audio -ar 48000 -ac 1 voice_48k.wav`
2. Denoise with DeepFilterNet:
   `deepFilter voice_48k.wav -o cleaned/`
3. Normalize loudness to **`-14 LUFS`** and trim dead silences (`>0.4s`) before syncing visuals and captions.
4. Respect `--no-bgm` / SFX-only defaults on `beat-dump` and `scrapbook-recap` when prepping for Instagram trending audio; when BGM is used under voiceover, duck it to `-22 dB` and layer crisp transition SFX.

---

## 7. Manual Editability & ChatCut Export
- Always store editable text, timings, colors, and asset paths in a clean `config.json`.
- Support exporting/importing separated **video, caption, music, and SFX tracks** into **ChatCut Desktop** so every layer remains manually editable.

---

## 8. Mandatory Pre-Render QA Gate (BLOCKING)
Do **NOT** declare any video finished or export a final delivery MP4 until ALL three checks pass:
1. **100% Caption Proofread:** Check every Roman Hinglish / English caption line and kinetic word for spelling, punctuation, and spacing (**zero merged words**, zero broken Devanagari glyphs).
2. **Audio-to-Caption Sync Audit:** Verify exact word-to-audio caption alignment across the full duration (**tolerance `<= 0.15s` — zero end-of-video drift**).
3. **5-Keyframe Visual Inspection:** Render and visually inspect **5 evenly spaced keyframes** across the timeline to verify:
   - Mobile 9:16 safe-zone margins (no overlap with Instagram Reels right-side icons or bottom caption UI).
   - High visual contrast, clean cutouts/grading, and non-repetitive format adherence.
   - **Zero** broken, unstyled, or black frames.
