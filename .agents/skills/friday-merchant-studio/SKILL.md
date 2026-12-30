---
name: friday-merchant-studio
description: Create viral motion graphics videos in 5 signature styles (editorial-red, kinetic-captions, poetic-hindi, apple-ui-viral, 3d-ui-motion) with Step 0 auto-research, beat-sheet planning, mandatory AI audio noise removal, strict motion physics, and editable config/ChatCut export using Remotion or HyperFrames.
---

# Viral Motion Video Rules (v2.1)

## Step 0: Pre-Production Research & Viral Beat Sheet (MANDATORY — RUN FIRST)
- **Smart Auto-Research:** If the topic is informational, science, tech, business, or news, ALWAYS run `tavily_search` / `tavily_research` first to pull 3–5 verified facts/numbers before scripting. If the video is purely personal (shayari, photo recap, or a locked user script), skip web search to save quota.
- **Viral Beat Sheet First:** Before coding, plan a tight beat sheet: **0–2.5s Scroll-Stop Hook** → **Visual Metaphor / UI Card Beats (every 1.0–1.5s)** → **Climax** → **Clear CTA/Outro**.

## Tool Routing Rules
- **Zero-footage motion graphics** (prompt + script only, no raw clips): Use **HyperFrames** or **Remotion** with `pexafy` stock photos, `rembg` cutouts, and `Pillow` grading.
- **3D WebGL UI motion graphics (`3d-ui-motion`):** Use **Remotion** (`@remotion/three` + React Three Fiber + Three.js) with `Config.setChromiumOpenGlRenderer('angle')` in `remotion.config.ts`.
- **Raw footage / timeline editing** (when the user gives video clips, wants manual timeline tweaks, trims, silences cut, or multi-track edits): Use the connected **ChatCut Desktop** MCP server so the edit stays on a real editable timeline (export 1080p MP4 locally or XML/DRP for Premiere/DaVinci).
- **Covers, thumbnails & Instagram carousels**: Use the connected **Canva** MCP server (`canva`) to generate and export matching 9:16 Reels covers, thumbnails, or slide carousels.

## 1. Mandatory Audio Pipeline (NEVER SKIP)
- If a raw voice recording is provided:
  1. Convert to 48kHz WAV: `ffmpeg -y -i input_audio -ar 48000 -ac 1 voice_48k.wav`
  2. Remove background noise: `deepFilter voice_48k.wav -o cleaned/`
  3. Normalize loudness to -14 LUFS and remove dead silences (>0.4s) before syncing visuals.
- If no voice file is provided: generate clean TTS voiceover with word-level timestamps.

## 2. Visual Sources & Local Image Pipeline
- **Stock photos:** Pull free stock photos via the `pexafy` MCP server when visual backgrounds, cutouts, or documentary photo assets are needed.
- **Animated vectors:** Pull Lottie motion-graphics animations via the `lottiefiles` MCP server when vector icons, transitions, or accents fit the beat.
- **Reels covers, thumbnails & carousels:** Use the Canva AI Connector MCP server (`canva_canva` / `canva`) to create, edit, resize, and export Reels covers, video thumbnails, and carousel designs.
- **Local cutouts & color-grading:** Use `rembg` (with `onnxruntime`) for local AI background removal/cutouts and `Pillow` for high-contrast B&W treatments, duotones, framing, and color-grading before compositing in Remotion or HyperFrames.

## Optional Gemini API CLI Capabilities (When Authenticated)
When `gemini-api` is authenticated (`gemini-api auth login`), use these optional tools:
- `gemini-api tts` / `voices` for natural Hindi/English voiceovers.
- `gemini-api music` for original background music beds (-22 dB under voiceover).
- `gemini-api image` for custom visuals, masks, or upscaling when `pexafy` lacks a match.
- `gemini-api transcribe` for accurate caption timestamps.
- `gemini-api video` only when explicitly requested by the user (since video generation may use paid API credits).

## 3. Visual Styles (User Picks One Mode)
### Mode A: `editorial-red` (Documentary / Explainer)
- Palette: Paper `#F4F1EA`, Ink Black `#0D0D0D`, Accent Red `#C8102E`.
- Typography: Bold Inter / Helvetica Neue with tight tracking. Small setup words, massive bold hero punch words.
- Visuals: High-contrast B&W cutouts, red geometric frames/circles, split-screen cuts, literal visual metaphors synced to beat timestamps (0.8s–1.8s per scene).

### Mode B: `kinetic-captions` (High-Retention Reels)
- Bold white sans-serif with `#E11D48` red highlight on emotional/action keywords.
- Snappy spring entrances (`damping: 12, stiffness: 220`), subtle directional motion blur, mixed stacked clusters, occasional curved/tilted hero words.

### Mode C: `poetic-hindi` (Shayari / Storytelling)
- Background: Smooth gradient transitions from warm parchment `#E8D7B9` to deep midnight indigo `#242842`.
- Visuals: Minimalist SVG line-art with `stroke-dashoffset` draw-on animations, thin crimson accent lines `#B8252F`, and subtle warm gold particle trails `#F2B84B`.
- Dual Captions: Top-left italic Roman Hinglish subtitle with red keyword highlight + centered large Devanagari hero word (`Noto Serif Devanagari` / `Rozha One`) synced to audio beats.

### Mode D: `apple-ui-viral` (Floating UI + 3-Layer Depth + Hand-Drawn Marker Style)
- **Palette:** Studio off-white `#F5F5F7` (subtle radial light), Jet Black `#111111`, Signature Crimson `#E63946`, Pure White `#FFFFFF` UI cards with soft drop shadows (`0 20px 50px rgba(0,0,0,0.12)`).
- **3-Layer Depth Sandwich:**
  - *Back:* Studio backdrop + giant bold condensed hero words (`Inter Black` / `Montserrat Black`) + minimal micro-accents (`+`, `×`, `✦`, thin red rings).
  - *Middle:* Smooth anti-aliased subject cutout (`rembg`) overlapping the giant background text.
  - *Front:* Slightly tilted (`-6deg` to `+6deg`) floating UI components — pill badges, animated red line-chart cards, mini timeline widgets, orbiting Reel cards, avatar clusters, and interactive comment/DM bars with live typing cursor + checkmark confirmation bubbles.
- **Hand-Drawn Marker Overlays:** Animate organic red SVG marker circles, underlines, and curved arrows (`stroke-dashoffset`) around key punch words.

### Mode E: `3d-ui-motion` (Tier 1 3D UI & WebGL Motion Graphics)
- **Engine:** `@remotion/three` (`<ThreeCanvas width={width} height={height}>`) + React Three Fiber + Three.js (`Config.setChromiumOpenGlRenderer('angle')` in `remotion.config.ts`).
- **Core 3D UI Components:**
  - 3D floating smartphone/laptop mockups displaying live app UI or video textures with smooth orbital camera moves.
  - 3D floating glassmorphism UI cards (`perspective`, `rotateX/Y/Z` flips, soft studio lighting, subtle reflections).
  - 3D data visuals: glowing bar charts, rotating wireframe/textured globes, and depth particle fields for tech/science explainers.
- **Strict Remotion Three Rules:** Always animate deterministically with `useCurrentFrame()` (NEVER `useFrame()`), always pass `layout="none"` to any `<Sequence>` inside `<ThreeCanvas>`, and keep zero static frames (>0.3s freeze forbidden).

## 4. Motion Physics & Manual Editability Rules (Applies to ALL Modes)
- **Anti-Slideshow Rule:** ZERO static frames (>0.3s freeze is forbidden). Use full-bleed edge-to-edge visuals for photo/recap videos (no small dead boxes with 50% empty canvas), continuous subtle camera push-in (`1.0 → 1.06`), snappy spring physics (`stiffness: 260, damping: 16`), directional motion blur on whip/zoom transitions, and crisp SFX hits (UI pop, whoosh, marker scribble, keyboard typing, shutter click).
- **Manual Editability:** Always save editable text, timings, and colors in a clean `config.json`, open live preview when requested, and support exporting/importing separate video, caption, music, and SFX tracks into **ChatCut Desktop** so the user can tweak anything manually.

## 5. Output Standard
- Default aspect ratio: 1080x1920 (9:16), 30fps or 60fps MP4.
- Never use watermarked stock clips or generic slideshow fades. Render locally and verify audio sync before finishing.

## Visual & Audio Polish Upgrades (Mandatory)
- **Captions size & placement:** Make caption chips and hero punch words ~1.4× larger and centered inside the mobile 9:16 safe zone to avoid large empty bottom space.
- **Cutout readability:** Never crush human silhouettes to pure flat black; preserve subtle grayscale highlight detail or add a thin crimson rim outline.
- **Sound design:** Layer a subtle low-volume background music/drone bed (-22 dB under voiceover) plus crisp UI click/whoosh SFX hits on scene transitions.
