# Connected Film, Direction & Editing Ecosystems (v1.2.0)

**Friday Merchant Studio** acts as the **Master Creative Director & Router** connecting four complementary production ecosystems into one unified, 100% free local CPU/WebGL pipeline — so the agent automatically picks the strongest **style**, **direction method**, **editing workflow**, **renderer**, and **audio master** for every brief.

---

## 1. Integrated Ecosystem Map

| Engine / Skill | Upstream Source | License | Core Role Inside Friday Merchant Studio |
| :--- | :--- | :--- | :--- |
| **HyperFrames** | `heygen-com/hyperframes` *(local CLI)* | Check upstream | Primary HTML/CSS/SVG/GSAP/Canvas local video renderer (deterministic `seek()`, `check`, `snapshot`, fast `grain.png`). |
| **Lemo-Opuscar** *(99 Code-Rendered Film Styles)* | [`lemomo-ai/lemo-opuscar`](https://github.com/lemomo-ai/lemo-opuscar) | Code: MIT · Docs: CC BY-NC 4.0 *(credit Lemomo / LemoLab)* | Style universe of **99 code-rendered film aesthetics** (zero video generation model). Installed separately via upstream skill/library; routed by family below. |
| **Cinetic & Cinetic Studio** *(Launch Film Direction)* | [`Leonxlnx/cinetic`](https://github.com/Leonxlnx/cinetic) | **MIT** | Film director's methodology: `BRIEF → Story → Concept → Devices → BEATS → World → Join Test → Polish Loop`, 9 quality laws, `output-big`, smooth exponential curves, Remotion motion kit. |
| **Reel Factory Editor** *(Short-Form Video Editing)* | Synthesized from [`mareFernando03/reels-factory`](https://github.com/mareFernando03/reels-factory), [`ashkanRmk/reel-factory`](https://github.com/ashkanRmk/reel-factory), [`dariusmora468/reel-editor-skill`](https://github.com/dariusmora468/reel-editor-skill) | **MIT** | Raw footage → tight edited 9:16 Reels: 10 ms RMS jump-cutting (`scripts/tight_cut_analyzer.py`), beat-accurate HyperFrames edits, face-aware captions/titles, 6-role editorial workflow, `>=85/100` critique gate, repackage-without-rerender. |

> **License Hygiene Note:** This guide contains **original restructured routing rules only**. Lemo-Opuscar's `STYLE.md` docs remain under **CC BY-NC 4.0** in the upstream repository and are **not** bundled verbatim inside `friday-merchant-studio`. Always credit *"Lemo-Opuscar by Lemomo (LemoLab)"* when referencing upstream style guides.

---

## 2. Automatic Decision Router (How the Studio Picks for You)

Run this decision tree on **every** new brief before scripting or writing code:

1. **What is the input?**
   - **Raw talking-head / podcast / multi-take video** → Load **`reel-factory-editor`** (transcribe once → pick strongest hook & last good take → run `scripts/tight_cut_analyzer.py` → face-aware captions + B-roll landing `0.1–0.2 s` before spoken word → `>=85/100` critique rubric).
   - **Curated photos / muted B-roll** → Choose **`beat-dump`**, **`raw-to-final`**, or **`scrapbook-recap`** (with `--no-bgm` / SFX-only when pairing with Instagram trending audio).
   - **Software / SaaS / app / product launch / feature update / visual article** → Load **`cinetic`** or **`cinetic-studio`** direction rules (connected story, signature motif, `Join Test`, `Polish Loop`, phone-readable UI) rendered in **Remotion** or **HyperFrames**.
   - **Artistic / historical / illustrated / documentary / stylized short film (zero footage)** → Select a matching **Lemo-Opuscar style family** below (or **Mode 7 `paper-cut-vox`** for science/perception explainers, or **Mode 6 `charai`** for 2D cartoon skits).
   - **Shayari / moody cinematic Hindi storytelling** → Choose **Mode 2 `poetic-hinglish`** (35mm grain, editorial negative space, serif/typewriter type, Roman Hinglish subtitles, calm pacing).
2. **Which renderer?**
   - HTML/CSS/SVG/GSAP/Canvas/2D paper-cut/documentary → **HyperFrames** (single `<audio id="audio-mix">`, pre-baked `grain.png`, `snapshot --at a,b,c`).
   - React / 3D WebGL / `@remotion/three` / Cinetic kit → **Remotion** (`gl: "angle"`, `useCurrentFrame()` only).
   - 2D cartoon characters & lip-sync → **CharAI** composited into HyperFrames/Remotion.
   - Multi-track manual timeline finishing → **ChatCut Desktop** (`chatcut-tracks-<project>/`).
3. **Which audio stack?**
   - Always attach **Friday Merchant Studio v1.1.0+ Audio Engine** (`references/audio-foley-and-voice.md` + `scripts/foley_audio_toolkit.py`): single-take energetic Hinglish female VO (`en-in-commercial-2`, `gemini-3.8-flash-lite-tts`), DeepFilterNet 48 kHz cleanup, crisp `75 Hz – 6.8 kHz` paper/text/animation micro-foley, optional auto-ducked 112 BPM curiosity soundtrack, **two-pass `-14.0 LUFS` single-track master**.
   - *Exception:* Cinetic launch films prefer **dry, quiet, restrained foley** (no bells/chimes/whooshes on endings — music tail only); `beat-dump` / `scrapbook-recap` support `--no-bgm` / SFX-only.

---

## 3. Lemo-Opuscar 99-Style Taxonomy (Quick Family Index)

When a brief calls for a distinctive visual world, pick **one** family and (if `lemo-opuscar` is installed) inspect that slug's upstream `STYLE.md`:

- **Editorial, Paper & Print (pairs great with `paper-cut-vox`):**
  `archive-lighttable`, `blueprint`, `briefing-board`, `engraving`, `halftone-dossier`, `instruction-manual`, `marker-paper`, `paper-lantern`, `paper-popup`, `papercut-red`, `printed-long-take`, `risograph`, `silkscreen-poster`, `sketchnote`, `urban-sketch`, `vintage-collage`, `woodcut`
- **Documentary, Science & Visual Investigation:**
  `assembly-line-diagram`, `caption-news`, `chalkboard`, `circuit-board`, `dark-documentary`, `data-physical`, `dataviz`, `flat-space-explainer`, `hardcore-info`, `iso-infographic`, `lidar-survey`, `map-explainer`, `microscope`, `news-package`, `newsreel`, `oscilloscope-math`, `pip-simulation`, `satellite-briefing`, `security-xray`, `spreadsheet`, `teardown`, `telestrator`, `thermal-camera`, `transit-map`, `visual-investigation`, `whiteboard`
- **Painterly & Fine Art (great for `poetic-hinglish` & storytelling):**
  `art-deco`, `colored-pencil`, `crayon-book`, `double-exposure`, `firefly-pointillism`, `gilded-illumination`, `impasto`, `ink-wash`, `ipad-sketch`, `one-line`, `pen-plotter`, `stained-glass`, `ukiyoe`, `watercolor`
- **Cinema, Retro & Analog:**
  `ascii-crt`, `city-symphony`, `countdown`, `kino-montage`, `neon-tubes`, `one-bit-dither`, `scratch-film`, `silent-film`, `spy-titles`, `text-flash-cuts`, `tilt-shift`
- **3D Worlds, Diorama & Product:**
  `backrooms`, `brick-toy`, `crayon-world`, `dark-keynote`, `desktop-flythrough`, `glass-product`, `hd-2d`, `hologram-hud`, `lowpoly-island`, `memphis-diorama`, `white-model`
- **Motion Graphics, UI & Design Systems:**
  `bauhaus-shapes`, `flow-field`, `living-screencast`, `pictogram-motion`, `silhouette-rhythm`, `swiss-motion`
- **Cartoon, Comics & Games (pairs with `charai`):**
  `cel-anime-80s`, `comic-history`, `game-show`, `manga-panels`, `microgame`, `midcentury-toon`, `pixel-rpg`, `pop-art`, `rubber-hose`, `scifi-toon`, `shadow-puppet`, `stick-explainer`

*(Note: Style library slugs reflect the upstream `lemomo-ai/lemo-opuscar` catalog; verify availability and per-style credits in that repo before use.)*

---

## 4. Cinetic Launch Film Direction Checklist (Restructured MIT Rules)

Apply whenever producing a **product launch, feature reveal, software demo, promo, or visual article**:

1. **Connected Story (`BRIEF.md` + `BEATS.md`):** Show input → connected changes → visible result. Make the product recognizable in the **first 2 seconds** and intelligible **even on mute**.
2. **Smooth Exponential Motion:** Never linear ramps, never dead holds (`live`/`drift` on read holds), never screen shakes/flashes, never repeated entrances more than twice.
3. **One World & One Motif:** One palette, one sans-serif type voice, one material family, and one **signature motif** carried from opening through joins to ending.
4. **Join Test (Mandatory):** Every cut lists *what visible object/point carries across the cut*. Nothing carried → clean hard cut on the beat. Never cross-fade empty frames.
5. **Show UI Big (`output-big`):** One focused component at phone-readable scale at a time; never a cluttered full-screen dashboard dump.
6. **Composition Variety & Spectacle:** Tag every beat's composition; never repeat two identical compositions back-to-back. Include **one** crafted 1.5–2.5 s spectacle beat and **one** named poster frame built first.
7. **2-Pass Motion + Polish Loop:** Inspect consecutive frames across every join and fix every clipped digit, overlap, empty slab, or pop before final render.
8. **Ending Restraint:** Launch lockup `<= 2.5 s`, grown out of an on-screen object; hold `1–1.5 s` clean end frame.

---

## 5. Reel Factory Editing Standards (Restructured MIT Rules)

Apply whenever cutting **raw talking-head footage, podcasts, multi-take shoots, or trend remakes**:

1. **10 ms RMS Tight Cuts:** Run `scripts/tight_cut_analyzer.py` on denoised 48 kHz mono WAV (`0.05 s` pre-roll, `0.07 s` tail pad, pauses `>= 0.14 s` → `0.12 s`, `10 ms` fade-in / `40 ms` fade-out, max gap `<= 0.25 s`).
2. **Last-Good-Take + Sacred Meaning:** Keep the last clean take of repeated lines; never splice two half-sentences into a claim the speaker didn't make.
3. **Face & Safe-Zone Protection:** Face visible `>= 65%` of talking-head duration; keep text off eyes/mouth; respect 9:16 Reels margins (`y: 250..1500`, avoid `x > 930` between `y: 1000..1500`); captions hidden by graphics `<= 35%`.
4. **Beat-Accurate & Visual Cadence:** Verify true BPM against actual reference cuts (watch octave/half-time librosa confusion); drop visuals `0.1–0.2 s` before named words; max 2 styles per Reel.
5. **Pre-Render Critique Gate (`>= 85/100`):** Score hook, narrative arc, pacing, audio tightness, safe zones, captions, and visual contrast before final export. Treat **cover/title/caption changes as repackage-only** (never re-render the video for packaging edits!).

---

## 6. Installing the Optional Companion Skills

```bash
# Cinetic & Cinetic Studio (MIT — Launch Film Direction)
git clone --depth 1 https://github.com/Leonxlnx/cinetic.git
# Copy skills/cinetic and skills/cinetic-studio into .agents/skills/

# Lemo-Opuscar (Code: MIT / Docs: CC BY-NC 4.0 — 99 Code-Rendered Film Styles)
git clone --depth 1 --filter=blob:none --no-checkout https://github.com/lemomo-ai/lemo-opuscar.git
# Install plugin/skills/lemo-opuscar into .agents/skills/ (run upstream setup.sh for the full library)

# Reel Factory reference ecosystems (MIT — already synthesized into reel-factory-editor)
# - https://github.com/mareFernando03/reels-factory
# - https://github.com/ashkanRmk/reel-factory
# - https://github.com/dariusmora468/reel-editor-skill
```
