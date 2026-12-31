"""Analyze a reference video URL (Instagram/YouTube/Shorts) into a permanent Style Blueprint.

Downloads temporarily to <workspace>/.tmp_ref/<style_name>/video.mp4 (auto-fallback to
Chrome/Edge cookies if needed), extracts <=15 keyframes every 1.2s plus FFprobe/audio
pacing metadata, generates references/blueprints/<style_name>.md via Gemini Vision (or
structured template when --extract-only is set), and immediately deletes .tmp_ref/<style_name>/.
"""

import argparse
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent


def find_workspace_root() -> Path:
    """Resolve the project workspace root where .tmp_ref/ lives."""
    if SKILL_DIR.parent.name == "skills" and SKILL_DIR.parent.parent.name == ".agents":
        return SKILL_DIR.parents[2]
    return Path.cwd()


def sanitize_style_name(name: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", name.strip()).strip("-").lower()
    if not slug:
        raise ValueError(f"Invalid style_name: {name!r}")
    return slug


def yt_dlp_cmd() -> list[str]:
    exe = shutil.which("yt-dlp")
    return [exe] if exe else [sys.executable, "-m", "yt_dlp"]


def download_video(url: str, video_path: Path) -> str:
    """Download video with automatic Chrome/Edge cookie fallback."""
    base = yt_dlp_cmd() + [
        "--no-playlist",
        "--no-warnings",
        "-f",
        "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b",
        "--merge-output-format",
        "mp4",
        "-o",
        str(video_path),
    ]
    attempts: list[tuple[str, list[str]]] = [
        ("direct", []),
        ("chrome-cookies", ["--cookies-from-browser", "chrome"]),
        ("edge-cookies", ["--cookies-from-browser", "edge"]),
    ]
    errors: list[str] = []
    for label, extra in attempts:
        if video_path.exists():
            video_path.unlink()
        proc = subprocess.run(base + extra + [url], capture_output=True, text=True)
        if proc.returncode == 0 and video_path.exists() and video_path.stat().st_size > 0:
            return label
        stderr = (proc.stderr or proc.stdout or "").strip().splitlines()
        errors.append(f"{label}: {stderr[-1] if stderr else 'unknown error'}")
    raise RuntimeError("yt-dlp failed across all modes -> " + " | ".join(errors))


def probe_media(video_path: Path) -> dict:
    """Extract duration, resolution, FPS, codec, scene-cut, and audio pacing metadata."""
    probe = subprocess.run(
        [
            "ffprobe",
            "-v",
            "quiet",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(video_path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    info = json.loads(probe.stdout)
    streams = info.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), {})
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    duration = float(info.get("format", {}).get("duration") or v_stream.get("duration") or 0.0)
    fps_raw = v_stream.get("r_frame_rate", "30/1")
    num, _, den = fps_raw.partition("/")
    fps = round(float(num) / float(den), 2) if den and float(den) else 30.0

    # Audio loudness & silence gaps
    audio_stats = {"mean_volume_db": None, "max_volume_db": None, "silence_segments": 0}
    if a_stream:
        aproc = subprocess.run(
            [
                "ffmpeg",
                "-i",
                str(video_path),
                "-af",
                "volumedetect,silencedetect=noise=-35dB:d=0.35",
                "-f",
                "null",
                "-",
            ],
            capture_output=True,
            text=True,
        )
        alog = aproc.stderr or ""
        m_mean = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", alog)
        m_max = re.search(r"max_volume:\s*([-\d.]+)\s*dB", alog)
        audio_stats["mean_volume_db"] = float(m_mean.group(1)) if m_mean else None
        audio_stats["max_volume_db"] = float(m_max.group(1)) if m_max else None
        audio_stats["silence_segments"] = len(re.findall(r"silence_start:", alog))

    # Scene-cut pacing estimate
    sproc = subprocess.run(
        [
            "ffmpeg",
            "-i",
            str(video_path),
            "-vf",
            "select='gt(scene,0.35)',showinfo",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    )
    cut_times = [
        round(float(m), 2)
        for m in re.findall(r"pts_time:([\d.]+)", sproc.stderr or "")
    ]
    estimated_shots = len(cut_times) + 1
    avg_shot_len = round(duration / estimated_shots, 2) if duration > 0 else 0.0

    return {
        "duration_sec": round(duration, 2),
        "width": v_stream.get("width"),
        "height": v_stream.get("height"),
        "fps": fps,
        "video_codec": v_stream.get("codec_name"),
        "has_audio": a_stream is not None,
        "audio_codec": a_stream.get("codec_name") if a_stream else None,
        "audio_pacing": audio_stats,
        "estimated_scene_cuts": cut_times[:25],
        "avg_shot_length_sec": avg_shot_len,
    }


def extract_keyframes(video_path: Path, frames_dir: Path) -> list[Path]:
    """Extract keyframes every 1.2s, capped at 15 frames."""
    frames_dir.mkdir(parents=True, exist_ok=True)
    pattern = str(frames_dir / "frame_%02d.jpg")
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(video_path),
            "-vf",
            "fps=1/1.2",
            "-frames:v",
            "15",
            "-q:v",
            "2",
            pattern,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return sorted(frames_dir.glob("frame_*.jpg"))


def analyze_frames_with_gemini(frames: list[Path], meta: dict, style_name: str, url: str) -> str | None:
    """Visually inspect extracted frames via Gemini Vision using GEMINI_API_KEY env var."""
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key or not frames:
        return None

    prompt = (
        f"You are analyzing a reference video for the style blueprint '{style_name}'.\n"
        f"Measured FFprobe/FFmpeg metadata:\n{json.dumps(meta, indent=2)}\n\n"
        "Visually inspect all attached chronological keyframes (sampled every 1.2s) and produce a "
        "crisp, actionable Markdown Style Blueprint with these exact sections:\n"
        "1. **Hook (0–2s)** — exact visual/subject/motion hook that stops the scroll.\n"
        "2. **Cut Rhythm & Pacing** — shot cadence, camera movement, transition style, and timing.\n"
        "3. **2D / 3D / Cartoon Motion Language** — overlays, cutouts, parallax, 3D cards, or analog stillness.\n"
        "4. **Typography Hierarchy** — font feel (serif/editorial/typewriter/condensed), sizing, placement, contrast.\n"
        "5. **Caption Style & Sync Pattern** — Roman Hinglish/English style, word-highlight cadence, safe-zone placement.\n"
        "6. **Color, Lighting Mood & Grain** — palette, highlights/shadows, golden-hour warmth, film grain level.\n"
        "7. **Audio / SFX Curve** — voiceover vs trending audio suitability, BGM/SFX energy curve.\n"
        "8. **Recommended Format Mode** — map to one `friday-merchant-studio` mode (`beat-dump`, `poetic-hinglish`, `raw-to-final`, `editorial-3d`, `scrapbook-recap`, or `charai`).\n"
        "9. **Strict Originality Rule** — remind the creator to copy ONLY structure, pacing, lighting feel, and typography hierarchy — NEVER copy original footage, script, or content.\n"
        f"Include the source URL ({url}) only as reference metadata. Keep it concise and production-ready."
    )

    parts: list[dict] = [{"text": prompt}]
    for frame in frames[:15]:
        b64 = base64.b64encode(frame.read_bytes()).decode("ascii")
        parts.append({"inline_data": {"mime_type": "image/jpeg", "data": b64}})

    payload = json.dumps({"contents": [{"parts": parts}]}).encode("utf-8")
    req = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        candidates = data.get("candidates") or []
        if not candidates:
            return None
        text_parts = candidates[0].get("content", {}).get("parts", [])
        return "\n".join(p.get("text", "") for p in text_parts if p.get("text")).strip() or None
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def build_blueprint_markdown(
    style_name: str,
    url: str,
    download_mode: str,
    meta: dict,
    frames: list[Path],
    vision_body: str | None,
) -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    header = (
        f"# Style Blueprint: `{style_name}`\n\n"
        f"- **Generated:** {now}\n"
        f"- **Reference URL:** {url}\n"
        f"- **Download Mode:** {download_mode}\n"
        f"- **Duration / Resolution / FPS:** {meta['duration_sec']}s · {meta['width']}x{meta['height']} · {meta['fps']}fps\n"
        f"- **Avg Shot Length:** {meta['avg_shot_length_sec']}s (estimated cuts at {meta['estimated_scene_cuts']})\n"
        f"- **Audio Pacing:** has_audio={meta['has_audio']}, mean={meta['audio_pacing']['mean_volume_db']} dB, "
        f"max={meta['audio_pacing']['max_volume_db']} dB, silences={meta['audio_pacing']['silence_segments']}\n"
        f"- **Keyframes Sampled:** {len(frames)} frames (every 1.2s, max 15)\n\n"
        "---\n\n"
    )
    if vision_body:
        return header + vision_body + "\n"

    template = (
        "## 1. Hook (0–2s)\n- [Inspect frames 01–02 and fill visual hook]\n\n"
        "## 2. Cut Rhythm & Pacing\n- Avg shot length measured above; note camera moves & transitions.\n\n"
        "## 3. 2D / 3D / Cartoon Motion Language\n- [Note 2D cutouts, 3D cards, or analog stillness]\n\n"
        "## 4. Typography Hierarchy\n- [Note serif/typewriter/kinetic choices & placement]\n\n"
        "## 5. Caption Style & Sync Pattern\n- [Note Roman Hinglish/English styling & safe zones]\n\n"
        "## 6. Color, Lighting Mood & Grain\n- [Note palette, golden-hour warmth, 35mm grain]\n\n"
        "## 7. Audio / SFX Curve\n- [Note VO vs trending audio fit & SFX hits]\n\n"
        "## 8. Strict Originality Rule\n"
        "- Copy **structure, pacing, lighting feel, and motion grammar ONLY** — NEVER copy original footage, scripts, or content.\n"
    )
    return header + template


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze a reference video URL into a Style Blueprint.")
    parser.add_argument("video_url", nargs="?", help="Instagram Reel, YouTube, or YouTube Shorts URL")
    parser.add_argument("style_name", help="Blueprint slug (e.g. golden-hour-shayari)")
    parser.add_argument(
        "--extract-only",
        action="store_true",
        help="Keep .tmp_ref/<style_name>/frames so an agent can inspect them with read_file before running --cleanup-only",
    )
    parser.add_argument(
        "--cleanup-only",
        action="store_true",
        help="Delete .tmp_ref/<style_name>/ immediately and exit",
    )
    args = parser.parse_args()

    style_slug = sanitize_style_name(args.style_name)
    workspace_root = find_workspace_root()
    tmp_dir = workspace_root / ".tmp_ref" / style_slug

    if args.cleanup_only:
        if tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)
        print(json.dumps({"status": "cleaned", "tmp_dir": str(tmp_dir)}))
        return

    if not args.video_url:
        parser.error("Provide <video_url> and <style_name>, or pass --cleanup-only <style_name>.")

    blueprints_dir = SKILL_DIR / "references" / "blueprints"
    blueprints_dir.mkdir(parents=True, exist_ok=True)
    blueprint_path = blueprints_dir / f"{style_slug}.md"

    tmp_dir.mkdir(parents=True, exist_ok=True)
    video_path = tmp_dir / "video.mp4"
    frames_dir = tmp_dir / "frames"

    cleaned = False
    try:
        download_mode = download_video(args.video_url, video_path)
        meta = probe_media(video_path)
        frames = extract_keyframes(video_path, frames_dir)
        vision_body = None if args.extract_only else analyze_frames_with_gemini(frames, meta, style_slug, args.video_url)
        blueprint_md = build_blueprint_markdown(style_slug, args.video_url, download_mode, meta, frames, vision_body)
        blueprint_path.write_text(blueprint_md, encoding="utf-8")

        if args.extract_only and video_path.exists():
            video_path.unlink()
    finally:
        if not args.extract_only:
            shutil.rmtree(tmp_dir, ignore_errors=True)
            cleaned = not tmp_dir.exists()

    print(
        json.dumps(
            {
                "status": "OK",
                "style_name": style_slug,
                "blueprint_path": str(blueprint_path),
                "vision_populated": bool(vision_body),
                "frames_extracted": len(frames) if "frames" in locals() else 0,
                "frames_dir": str(frames_dir) if args.extract_only else None,
                "tmp_cleaned": cleaned,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
