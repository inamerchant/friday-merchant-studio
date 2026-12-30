---
name: friday-merchant-studio
description: Create zero-footage viral motion graphics videos in 3 signature styles (editorial-red, kinetic-captions, poetic-hindi) with mandatory AI audio noise removal and synced captions using Remotion or HyperFrames.
---

# Viral Motion Video Rules

## Tool Routing Rules
- **Zero-footage motion graphics** (prompt + script only, no raw clips): Use **HyperFrames** or **Remotion** with `pexafy` stock photos, `rembg` cutouts, and `Pillow` grading.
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

## 4. Output Standard
- Default aspect ratio: 1080x1920 (9:16), 30fps or 60fps MP4.
- Never use watermarked stock clips or generic slideshow fades. Render locally and verify audio sync before finishing.

## Visual & Audio Polish Upgrades (Mandatory)
- **Captions size & placement:** Make caption chips and hero punch words ~1.4× larger and centered inside the mobile 9:16 safe zone to avoid large empty bottom space.
- **Cutout readability:** Never crush human silhouettes to pure flat black; preserve subtle grayscale highlight detail or add a thin crimson rim outline.
- **Sound design:** Layer a subtle low-volume background music/drone bed (-22 dB under voiceover) plus crisp UI click/whoosh SFX hits on scene transitions.
