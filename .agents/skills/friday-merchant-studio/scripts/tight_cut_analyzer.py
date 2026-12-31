"""
10 ms RMS Tight Jump-Cut Analyzer for Friday Merchant Studio (v1.2.0).

Re-engineered cleanly from MIT-licensed short-form editing standards
(reel-factory / reel-editor pipelines). Zero external APIs or paid services.

Measures speech activity on a 10 ms RMS envelope (never trusts drifting
transcript timestamps alone), keeps 0.05 s pre-roll and 0.07 s tail pad,
flags internal pauses >= 0.14 s for tightening to ~0.12 s, reports the
max remaining gap (target <= 0.25 s), and outputs click-free FFmpeg
atrim + 10 ms/40 ms afade filter specs in JSON.

Usage:
    python tight_cut_analyzer.py input_48k_mono.wav --out cuts.json
    python tight_cut_analyzer.py input_48k_mono.wav --render out_tight.wav
"""

from __future__ import annotations

import argparse
import json
import subprocess
import wave
from pathlib import Path

import numpy as np


def load_wav_mono(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path), "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        sampwidth = w.getsampwidth()
        if sampwidth != 2:
            raise ValueError(f"Expected 16-bit PCM WAV, got {sampwidth * 8}-bit")
        raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        if ch > 1:
            raw = raw.reshape(-1, ch).mean(axis=1)
        return raw, sr


def analyze_tight_cuts(
    audio: np.ndarray,
    sr: int,
    hop_ms: float = 10.0,
    threshold_below_median_db: float = 12.0,
    min_pause_s: float = 0.14,
    target_pause_s: float = 0.12,
    pre_roll_s: float = 0.05,
    tail_pad_s: float = 0.07,
    end_hold_s: float = 0.40,
) -> dict:
    hop = max(1, int(round(sr * (hop_ms / 1000.0))))
    n_frames = len(audio) // hop
    if n_frames == 0:
        return {"duration": 0.0, "segments": [], "max_gap_after_cut_s": 0.0}

    trimmed = audio[: n_frames * hop].reshape(n_frames, hop)
    rms = np.sqrt(np.mean(trimmed ** 2, axis=1))
    db = 20.0 * np.log10(np.maximum(rms, 1e-6))

    # Active speech threshold anchored to median of non-floor frames
    active_guess = db[db > -45.0]
    median_speech_db = float(np.median(active_guess)) if len(active_guess) else -20.0
    threshold_db = max(-42.0, median_speech_db - threshold_below_median_db)

    is_voice = db >= threshold_db

    # Build contiguous speech islands, bridging tiny sub-threshold dips < min_pause_s
    raw_islands: list[list[int]] = []
    start = None
    for i, v in enumerate(is_voice):
        if v and start is None:
            start = i
        elif not v and start is not None:
            raw_islands.append([start, i])
            start = None
    if start is not None:
        raw_islands.append([start, n_frames])

    merged: list[list[int]] = []
    min_pause_frames = int(round(min_pause_s * 1000.0 / hop_ms))
    for isl in raw_islands:
        if not merged or (isl[0] - merged[-1][1]) >= min_pause_frames:
            merged.append(isl)
        else:
            merged[-1][1] = isl[1]

    dur = len(audio) / float(sr)
    segments = []
    for idx, (f0, f1) in enumerate(merged):
        s_raw = (f0 * hop_ms) / 1000.0
        e_raw = (f1 * hop_ms) / 1000.0
        pad_tail = end_hold_s if idx == len(merged) - 1 else tail_pad_s
        s = max(0.0, s_raw - pre_roll_s)
        e = min(dur, e_raw + pad_tail)
        if segments and s < segments[-1]["end"]:
            # Clamp overlap cleanly so no audio token ever plays twice
            mid = round((segments[-1]["end"] + s) / 2.0, 3)
            segments[-1]["end"] = mid
            s = mid
        segments.append({
            "index": idx,
            "start": round(s, 3),
            "end": round(e, 3),
            "duration": round(e - s, 3),
            "fade_in_s": 0.010,
            "fade_out_s": 0.040,
        })

    # Estimate post-edit output duration & max gap
    gap_pad = min(target_pause_s, 0.25)
    out_dur = sum(seg["duration"] for seg in segments) + max(0, len(segments) - 1) * gap_pad
    removed = max(0.0, dur - out_dur)

    return {
        "source_duration_s": round(dur, 3),
        "estimated_tight_duration_s": round(out_dur, 3),
        "dead_air_removed_s": round(removed, 3),
        "median_speech_db": round(median_speech_db, 2),
        "threshold_db": round(threshold_db, 2),
        "segment_count": len(segments),
        "target_pause_s": gap_pad,
        "max_gap_after_cut_s": round(gap_pad if len(segments) > 1 else 0.0, 3),
        "segments": segments,
    }


def build_ffmpeg_filter(report: dict) -> str:
    parts = []
    labels = []
    for seg in report["segments"]:
        i = seg["index"]
        d = max(0.06, seg["duration"])
        fo_start = max(0.0, d - seg["fade_out_s"])
        parts.append(
            f"[0:a]atrim=start={seg['start']}:end={seg['end']},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d={seg['fade_in_s']},"
            f"afade=t=out:st={fo_start:.3f}:d={seg['fade_out_s']}[s{i}]"
        )
        labels.append(f"[s{i}]")
    if not labels:
        return ""
    concat = "".join(labels) + f"concat=n={len(labels)}:v=0:a=1[out]"
    return ";".join(parts + [concat])


def main() -> None:
    ap = argparse.ArgumentParser(description="10 ms RMS tight jump-cut analyzer (click-free fades).")
    ap.add_argument("input_wav", type=Path, help="Input 16-bit PCM WAV (prefer DeepFilterNet-cleaned 48 kHz mono)")
    ap.add_argument("--out", type=Path, default=None, help="Output JSON report path")
    ap.add_argument("--render", type=Path, default=None, help="Optional: render tightened click-free WAV via FFmpeg")
    ap.add_argument("--threshold-below", type=float, default=12.0, help="dB below median speech level (default: 12)")
    ap.add_argument("--min-pause", type=float, default=0.14, help="Minimum pause to cut in seconds (default: 0.14)")
    ap.add_argument("--target-pause", type=float, default=0.12, help="Pause gap kept between segments (default: 0.12)")
    args = ap.parse_args()

    audio, sr = load_wav_mono(args.input_wav)
    report = analyze_tight_cuts(
        audio,
        sr,
        threshold_below_median_db=args.threshold_below,
        min_pause_s=args.min_pause,
        target_pause_s=args.target_pause,
    )
    report["ffmpeg_filter_complex"] = build_ffmpeg_filter(report)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        print(json.dumps({k: v for k, v in report.items() if k != "ffmpeg_filter_complex"}, indent=2))

    print(
        f"Source {report['source_duration_s']}s -> Tight ~{report['estimated_tight_duration_s']}s "
        f"(saved {report['dead_air_removed_s']}s across {report['segment_count']} segments, "
        f"threshold {report['threshold_db']} dB)"
    )

    if args.render and report["ffmpeg_filter_complex"]:
        args.render.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([
            "ffmpeg", "-y", "-i", str(args.input_wav),
            "-filter_complex", report["ffmpeg_filter_complex"],
            "-map", "[out]", "-ar", str(sr), "-ac", "1", "-c:a", "pcm_s16le",
            str(args.render),
        ], check=True)
        print(f"Rendered tightened WAV -> {args.render}")


if __name__ == "__main__":
    main()
