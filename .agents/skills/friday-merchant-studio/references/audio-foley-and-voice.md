# Audio, Energetic Hinglish Voice & Tactile Micro-Foley Standard (v1.1.0)

Distilled and ear-verified from the `brain-lies-science` production pipeline. Reuse these exact settings so every Reel lands at broadcast quality on the first try — zero flat/robotic voices, zero muffled SFX, zero loudness overshoot.

---

## 1. Enthusiastic Female Hinglish Voiceover (Preferred Default)

- **Primary engine & model:** `gemini-api tts` using **`gemini-3.8-flash-lite-tts`** (higher free-tier headroom than `gemini-3.8-flash-tts`, which caps at 10 req/day on Free Tier).
- **Primary voice (everyday conversational Hinglish, zero lag):** **`en-in-commercial-2`** (*24-year-old Indian influencer, speaks Hinglish — bright, breezy, youthful*), passed with `--language hi-IN`.
  - Other verified `en-IN` Hinglish female candidates: `en-in-concierge-2`, `en-in-csagent-8`, `en-in-csagent-6`, `en-in-advisor-4`.
  - **Voice discovery tip:** Filter `--language-code '["en-IN"]'` (NOT only `hi-IN`, which mostly lists regional dialects like Bhojpuri, Haryanvi, Awadhi, and Bundeli). On Windows PowerShell 5.1, invoke `gemini-api voices list` via Python `subprocess.run` to avoid JSON quote-stripping errors.
- **Single-Take Rule (CRITICAL):** Synthesize the **entire Reel script in ONE `gemini-api tts` call** with `<long pause>` markers between scenes. This consumes only 1 API call and guarantees 100% consistent energy, room tone, and voice across the whole video.
- **Language Rule (Normal Everyday Hinglish — NOT Shuddh Hindi):**
  - TTS text: Natural conversational Hindi-English mix (Devanagari for Hindi words + Latin for everyday English terms like `blind spot`, `auto-fill`, `millisecond`, `square A`, `RGB 120`, `color picker`, `save`). Avoid Sanskritized "Shuddh Hindi".
  - On-screen subtitles: **Clean Roman Hinglish ONLY** (prevents Devanagari font glitches), chunked cleanly with zero merged words.
- **Recommended `--style` prompt:**
  > `"super energetic, excited, enthusiastic, crisp, fast-paced, zero lag, warm friendly conversational everyday Hinglish science creator explaining a mind-blowing secret to a close friend, natural pauses only where marked, smiling voice with high curiosity and punchy emphasis on key reveals"`
- **Offline/no-quota fallback (`edge-tts`):**
  - Female: `hi-IN-SwaraNeural` (`rate="+18%"`, `pitch="+6Hz"`) or `en-IN-NeerjaExpressiveNeural` (`rate="+14%"`, `pitch="+4Hz"`).
  - Male: `hi-IN-MadhurNeural` (`rate="+8%"`, `pitch="-2Hz"`).

---

## 2. Exact Timestamp Sync (No Blind Estimates)

1. Run **20 ms RMS silence-gap detection** (`< -34 dB`, gap `>= 0.32 s`) on `vo_raw_full.wav`.
2. Optionally cross-check rough ranges via `gemini-api analyze -m gemini-helium` (or `gemini-api transcribe --format json`).
3. **Always ear-verify ambiguous scene boundaries** by slicing short 2–3 s checkpoints with FFmpeg and inspecting them with `read_file`. Snap every scene cut to the **exact silence midpoint** (`<= 0.05 s` alignment, zero clipped syllables).

---

## 3. Broadcast Vocal Mastering Chain (48 kHz)

1. Convert raw TTS output to 48 kHz mono PCM:
   ```powershell
   ffmpeg -y -i vo_raw_full.wav -ar 48000 -ac 1 -c:a pcm_s16le vo_48k.wav
   ```
2. Denoise with DeepFilterNet:
   ```powershell
   .venv-deepfilter\Scripts\deepFilter.exe vo_48k.wav -o cleaned\
   ```
   *(DeepFilterNet writes `cleaned\vo_48k_DeepFilterNet3.wav`.)*
3. Apply presence EQ, gentle compression, and VO loudness target:
   ```
   highpass=f=85,
   equalizer=f=320:width_type=q:w=1.2:g=-1.2,
   equalizer=f=4200:width_type=q:w=1.1:g=2.4,
   treble=g=1.2:f=9500,
   acompressor=threshold=-20dB:ratio=2.8:attack=6:release=85:makeup=2,
   loudnorm=I=-14:TP=-1.5:LRA=6.5,
   apad=whole_dur=<TOTAL>
   ```

---

## 4. Psychological Micro-Foley & Tactile SFX (Crisp, NOT Muffled!)

> **Critical Lesson Learned (v2 → v3):** Applying `lowpass=f=2400` plus negative gain (`-4.5 dB`) **buries** paper rustles, typewriter ticks, and animation pops on laptop/phone speakers. Keep crisp texture up to **`6.8 kHz`**!

- **SFX post-processing chain:**
  - Soft clip raw SFX bus: `np.tanh(sfx * 1.10) * 0.58`
  - FFmpeg polish: `highpass=f=75,lowpass=f=6800,acompressor=threshold=-16dB:ratio=2.2:attack=5:release=60`
  - Mix gain vs. VO (`1.0`): **`0.52`** (clearly tactile and subconsciously noticeable without ever overpowering narration).
- **Use `scripts/foley_audio_toolkit.py` primitives on every visible change:**
  | Visual Action | Generator | Psychological Purpose |
  | --- | --- | --- |
  | Scene transition / page turn | `sfx_paper_flip` | Tactile chapter reset |
  | Masking tape / textured card | `sfx_paper_crinkle` | Physical handmade feel |
  | Polaroid / swatch card drop | `sfx_card_slap` | Weight & table contact |
  | Headline / step card text entry | `sfx_text_write_burst` | Mechanical typewriter / text-edit cue |
  | Description / body line appears | `sfx_pen_write` | Subtle pen-on-paper reading cue |
  | Red SVG circle / arrow / underline | `sfx_marker_draw` | Felt-tip highlight attention |
  | Graphic element spring/snap in | `sfx_anim_pop` | Micro-reward for motion |
  | Sliding patch / proof bar glide | `sfx_whoosh_slide` | Spatial motion direction |
  | Animated eye blink (`scaleY`) | `sfx_eye_blink` | Living organic detail |
  | Animated counter (`0 → 80 ms`) | `sfx_ratchet_tick` (rising pitch) | Suspense & momentum |
  | Pushpin tack placement | `sfx_pin_snap` | Crisp board lock |
  | Highlight box snapping on target | `sfx_focus_lock` | Camera focus attention |
  | Rubber stamp landing | `sfx_stamp_thud` | Finality / proof weight |
  | Big reveal / optical proof / outro | `sfx_aha_chime` (`D5 + A5 + D6`) | Subconscious "Aha!" dopamine release |

---

## 5. Relatable Low-Volume Science Soundtrack (Free Local Stereo Synthesis)

- Compose via `compose_science_soundtrack(total_dur)` in `scripts/foley_audio_toolkit.py` (100% free, copyright-free, deterministic):
  - **Tempo & mood:** `112 BPM` Vox / Kurzgesagt-inspired curiosity groove (`Dm9 → Bbmaj7 → Fmaj7 → C6`).
  - **Layers:** Soft Rhodes-like chord pad, inquisitive stereo-bounced marimba/kalimba 8th-note ostinato, warm plucked bass (beats 1 & 3), subtle brushed shaker + muted kick pulse, gentle lift over the final `2.4 s`.
- **Auto-ducking envelope (never fights the voice):**
  - Smooth speech-activity envelope (`0.18 s` moving average window, scaled ×`8.0`, clamped `[0, 1]`).
  - Duck multiplier: `0.28 * (1.0 - 0.44 * vo_env)` (~`-19 dB` relative to VO while speaking, swelling smoothly to ~`-13 dB` in natural gaps and the ending tail).

---

## 6. Two-Pass `-14.0 LUFS` Final Master & Single-Track HyperFrames Rule

> **Critical Lesson Learned (v1 → v2/v3):** Mounting 3 separate `<audio>` tracks (`vo`, `sfx`, `bgm`) inside HyperFrames caused track summing to push the final MP4 to `-12.1 LUFS`.

- **Always pre-mix** `vo + sfx + bgm` into one stereo **`mix_master.wav`** using **two-pass FFmpeg `loudnorm`**:
  - Target: `I=-14.0:TP=-1.2:LRA=7.0:linear=true` (`48 kHz`, stereo PCM).
  - Verify actual exported MP4 with `ebur128=peak=true` (target: **`I: -14.0 ± 0.2 LUFS`**, **`Peak <= -1.0 dBFS`**).
- Mount **only one pre-mastered audio tag** in HyperFrames `index.html`:
  ```html
  <audio id="audio-mix" src="assets/audio/mix_master.wav" data-start="0" data-duration="52.85" data-volume="1.0"></audio>
  ```
  while copying separated stems (`vo_master.wav`, `sfx_track.wav`, `bgm_track.wav`, `mix_master.wav`, `timings.json`) to `chatcut-tracks-<project>/` for manual editing.
- **Ear-check BEFORE rendering/remuxing:** Listen to `mix_master.wav` with `read_file` to confirm every paper flip, text-write burst, animation cue, chime, and low soundtrack layer feels balanced.

---

## 7. CPU Render Optimization & Fast Audio-Only Remux

- **Pre-bake paper grain** into a static PNG (`assets/grain.png` via NumPy/Pillow) instead of live SVG `<feTurbulence>` — cut CPU HyperFrames render time sharply (e.g., `~5m 24s` for `52.9 s` @ `1080×1920 24 fps` on integrated laptop GPU).
- **Local fonts:** Copy Windows `.ttf` fonts (`bahnschrift.ttf`, `impact.ttf`, `georgiab.ttf`, `georgia.ttf`, `arialbd.ttf`) into `assets/fonts/` and reference via `@font-face` for 100% offline deterministic rendering.
- **HyperFrames CLI tips (Windows):**
  - `snapshot --at` expects **comma-separated** timestamps (`--at 1.8,6.5,13.8`), NOT repeated `--at` flags.
  - If `npx --no-install hyperframes` prompts to fetch a newer version, invoke the cached binary directly under `$env:LOCALAPPDATA\npm-cache\_npx\...\node_modules\hyperframes\bin\hyperframes.mjs`.
- **Fast Audio-Only Re-mix (ZERO re-render!):** When visuals are already approved and only voiceover/SFX/music changed:
  ```powershell
  ffmpeg -y -i approved_video.mp4 -i mix_master.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart -shortest output_vN.mp4
  ```
- **Visual Safe-Margin Rule:** Keep body copy right-margins clear of bottom-right rubber stamps (`right: 300px–370px`) and keep all content + Roman Hinglish captions inside 9:16 mobile safe zones (`x: 72..1008`, `y: 112..1670`).
