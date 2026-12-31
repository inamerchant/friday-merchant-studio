---
name: friday-merchant-studio
description: Visual Storytelling & Reference-Driven Studio (v1.2.0) — Unified Master Router for Nooraalam Merchant (@mdcreativepx.in / @iamnmerchant / merchanox). Connects HyperFrames, Lemo-Opuscar (99 code-rendered film styles), Cinetic & Cinetic Studio (launch film direction), Reel Factory Editor (10 ms RMS tight cutting, face-aware HyperFrames edits & >=85 critique rubric), Remotion, and CharAI — plus 7+ non-repetitive story formats, single-take energetic Hinglish female VO (gemini-3.8-flash-lite-tts en-in-commercial-2), crisp tactile micro-foley SFX + auto-ducked science soundtrack (-14.0 LUFS two-pass), video-link-first delivery, and blocking Pre-Render QA Gate.
---

# Friday Merchant Studio — Visual Storytelling & Reference-Driven Studio (v1.2.0)

> **Cross-Platform Release:** Runs on **Claude Code**, **Antigravity**, **OpenAI Codex CLI**, **ChatGPT** (Projects / Custom GPTs), **Cursor**, **Windsurf**, **Gemini CLI**, **GitHub Copilot**, **OpenCode**, **Cline / Roo Code**, and any Agent Skills-compatible assistant.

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
- **Output Standard:** Default `1080x1920` (9:16), `30fps` or `60fps` MP4 (`24fps` container for `paper-cut-vox` 12fps stepped motion). Never use watermarked stock clips or generic slideshow fades.
- **Video-Link-First Delivery (Mandatory):** Whenever a video render or audio remux finishes, **always put the direct clickable `file:///` link and local path right at the very top** of the final reply.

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

### Mode 7 — `paper-cut-vox` (Tactile Paper-Cut / Vox Science Documentary)
- **Best for:** Science & perception explainers, investigative breakdowns, optical illusions, and *"why does X happen?"* Reels.
- **Fact-First Rule:** Verify every on-screen number, date, and name via Tavily and record sources in `facts.md` before scripting. Draw real mathematical proofs accurately in SVG/code (e.g., exact pixel values).
- **Visuals:** Deterministic **12 fps stepped ("on twos")** motion inside a `24 fps` HyperFrames render. Torn archival paper cards (`#FBF7EE`) over warm cutting-mat cream (`#F1E6D0`), ink navy (`#14213D`), editorial red (`#B8312A`), highlight yellow (`#F2C230`), olive (`#4E7A56`). Pre-bake paper grain into `assets/grain.png` (NOT live SVG `<feTurbulence>` for fast CPU renders), copy local `.ttf` fonts into `assets/fonts/` for offline reliability, and use unified directional shadows, halftone corners, edge chromatic fringing, masking tape, pushpins, rubber stamps (keep body copy clear of bottom-right stamps!), and red SVG marker strokes (`stroke-dashoffset`).
- **Audio:** Energetic conversational Hinglish female VO + crisp tactile micro-foley SFX + low-volume auto-ducked 112 BPM curiosity soundtrack mastered two-pass to `-14.0 LUFS` (see Section 6 & `references/audio-foley-and-voice.md`).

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

## 5. Unified Tool Routing & Connected Ecosystems (Master Auto-Router — CPU / Free Local Stack)
> Full taxonomy, 99-style index, Cinetic launch direction laws, and Reel Factory editing rules live in **`references/connected-ecosystems.md`**.

**Automatic Decision Router (pick automatically before coding):**
- **Raw talking-head / podcast / multi-take video → `reel-factory-editor`:** Transcribe once → promote strongest hook & keep last good take (speaker meaning sacred) → run `scripts/tight_cut_analyzer.py` (10 ms RMS envelope, `0.05 s` pre-roll, `0.07 s` tail, pauses `>= 0.14 s` → `0.12 s`, `10 ms / 40 ms` click-free fades, max gap `<= 0.25 s`) → face-aware captions/titles (`face >= 65%`, IG safe zone `y: 250..1500`, right column `x < 930`) → visuals land `0.1–0.2 s` before named word → `>= 85/100` pre-render critique rubric → cover/caption changes repackage-only (zero video re-render!).
- **Product launch / SaaS / app demo / feature update / visual article → `cinetic` / `cinetic-studio` (MIT):** `BRIEF.md` + `BEATS.md` connected story → one world & signature motif → smooth exponential motion (never linear/dead holds/shakes) → `Join Test` across every cut → `output-big` phone-readable UI → 2-pass motion + polish loop → clean lockup (`<= 2.5 s`).
- **Artistic / historical / illustrated / documentary zero-footage film → `lemo-opuscar` (99 film styles in 7 families):** Route by style slug (Editorial/Paper, Documentary/Science, Painterly, Retro/Analog, 3D/Diorama, Motion/UI, Toon/Comics — full list in `references/connected-ecosystems.md`, respecting upstream CC BY-NC 4.0 docs license & LemoLab credit), or **Mode 7 `paper-cut-vox`** for science explainers.
- **Zero-footage / Motion Graphics & 3D WebGL:** Use **HyperFrames** (primary HTML/SVG/GSAP/Canvas engine — single `<audio id="audio-mix">`, pre-baked `grain.png`, comma-separated `snapshot --at`) or **Remotion** (`@remotion/three` with `gl: "angle"` for 3D, `useCurrentFrame()` only).
- **`motion-graphics-skills` (HyperFrames + GSAP + Three.js):** 64 specialist skills in `.agents/skills/` (including `motion-director`, `motion-design`, `canonical-motion-moves`, `title-sequence-3d`, `liquid-glass-25d`, `beat-sheet-director`, `safe-zone-qa`, `vox-explainer`, `paper-cut-motion`, `sfx-picker`, `gsap-*`) for kinetic typography, 2D/2.5D/3D sequences, and HyperFrames rendering.
- **`CharAI` (`tools/CharAI`, skill `charai`):** Local Node-only 2D character animation & lip-sync engine (`puppeteer-core` + Chrome/Edge + `ffmpeg`, zero GPU).
- **`gpt-researcher` + Tavily (`tools/gpt-researcher/run_research.py` + `.venv-researcher`):** Autonomous multi-source research alongside `tavily_search` / `tavily_research`, reading `GEMINI_API_KEY` and `TAVILY_API_KEY` from env vars only (DuckDuckGo fallback if `TAVILY_API_KEY` is unset in shell).
- **Raw Footage / Timeline Editing:** Use **ChatCut Desktop** MCP server for real multi-track timelines (`export` 1080p MP4 locally or XML/DRP).
- **Covers, Thumbnails & Carousels:** Use **Canva** MCP (`canva_canva` / `canva`).
- **Free Stock & Vectors:** Use `pexafy` for stock photos and `lottiefiles` for vector accents.
- **Optional Gemini API CLI (`gemini-api` when authenticated):** `tts`/`voices` (`gemini-3.8-flash-lite-tts` default), `music`, `image` (when stock lacks a match), `transcribe`/`analyze` (timestamps). *Never* call paid video generation (`gemini-api video`, Runway, Kling) without explicit user approval.

---

## 6. Mandatory Audio, Energetic Hinglish Voice & Tactile Micro-Foley Pipeline (NEVER SKIP)
> Full filter chains, voice discovery tips, and reusable generators live in `references/audio-foley-and-voice.md` and `scripts/foley_audio_toolkit.py`.

1. **Energetic Female Hinglish Voiceover (Default when VO is used):**
   - Prefer `gemini-api tts` with **`gemini-3.8-flash-lite-tts`** (avoids `gemini-3.8-flash-tts`'s 10 req/day Free Tier limit) and voice **`en-in-commercial-2`** (`--language hi-IN`, bright/youthful Hinglish creator). Filter `--language-code '["en-IN"]'` (not only `hi-IN`, which holds regional dialects) for other neutral Hinglish voices (`en-in-concierge-2`, `en-in-csagent-8`).
   - **Single-Take Rule:** Synthesize the **entire script in ONE call** separated by `<long pause>` markers (saves quota and guarantees consistent tone, energy, and room sound).
   - **Normal Everyday Hinglish (NOT Shuddh Hindi):** Conversational Hindi mixed naturally with everyday English words; keep on-screen captions in clean **Roman Hinglish** only.
   - **Offline Fallback (`edge-tts`):** `hi-IN-SwaraNeural` (`rate="+18%"`, `pitch="+6Hz"`), `en-IN-NeerjaExpressiveNeural`, or `hi-IN-MadhurNeural` (male).
   - **Exact Timestamp Lock:** Run 20 ms RMS silence-gap detection (`< -34 dB`, `>= 0.32 s`), cross-check with `gemini-api analyze`, and ear-verify ambiguous cut slices (`<= 0.05 s`, zero clipped syllables).
2. **48 kHz Denoise + Presence Vocal Chain:**
   - Resample: `ffmpeg -y -i input_audio -ar 48000 -ac 1 -c:a pcm_s16le vo_48k.wav`
   - Denoise: `deepFilter vo_48k.wav -o cleaned/` *(DeepFilterNet writes `vo_48k_DeepFilterNet3.wav`)*.
   - EQ + compression + VO norm: `highpass=f=85`, `equalizer=f=320:w=1.2:g=-1.2`, `equalizer=f=4200:w=1.1:g=2.4`, `treble=g=1.2:f=9500`, `acompressor=threshold=-20dB:ratio=2.8:attack=6:release=85:makeup=2`, `loudnorm=I=-14:TP=-1.5:LRA=6.5`.
3. **Psychological Micro-Foley SFX (Crisp, NOT Muffled!):**
   - Preserve crisp texture up to **`6.8 kHz`** (`highpass=f=75,lowpass=f=6800,acompressor=threshold=-16dB:ratio=2.2:attack=5:release=60`, mix `~0.52` vs VO `1.0`). **Never** bury paper/text SFX under a `2.4 kHz` low-pass.
   - Use `scripts/foley_audio_toolkit.py` so every visual change has a sound cue: **paper** (`sfx_paper_flip`, `sfx_paper_crinkle`, `sfx_card_slap`), **text-written** (`sfx_text_write_burst`, `sfx_pen_write`, `sfx_marker_draw`), and **animation/psychology** (`sfx_anim_pop`, `sfx_whoosh_slide`, `sfx_eye_blink` synced to `scaleY` blinks, rising `sfx_ratchet_tick` on counters, `sfx_pin_snap`, `sfx_focus_lock`, `sfx_stamp_thud`, `sfx_aha_chime` on reveals).
4. **Relatable Low-Volume Soundtrack (Auto-Ducked):**
   - Compose free local stereo curiosity bed (`compose_science_soundtrack`, `112 BPM`, `Dm9 → Bbmaj7 → Fmaj7 → C6`), auto-ducked smoothly via speech envelope (`0.28 * (1.0 - 0.44 * vo_env)`, ~`-19 dB` during speech, ~`-13 dB` in gaps/outro). Respect `--no-bgm` / SFX-only defaults on `beat-dump` and `scrapbook-recap`.
5. **Two-Pass `-14.0 LUFS` Pre-Master + Fast Remux Rule:**
   - Pre-mix `vo + sfx + bgm` via **two-pass FFmpeg `loudnorm=I=-14.0:TP=-1.2:LRA=7.0:linear=true`** into one stereo `mix_master.wav`, **listen to it before exporting**, and mount **only `<audio id="audio-mix">`** in HyperFrames (prevents 3-track summing overshoot). Verify final MP4 with `ebur128` (`I: -14.0 ± 0.2 LUFS`).
   - **Zero-Rerender Audio Updates:** When visuals are already approved and only audio changes, remux losslessly in ~2 s: `ffmpeg -y -i video.mp4 -i mix_master.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart -shortest output.mp4`.
   - **HyperFrames Tips:** Pre-bake grain as `assets/grain.png`; pass comma-separated `--at 1.8,6.5,13.8` to `snapshot`.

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
