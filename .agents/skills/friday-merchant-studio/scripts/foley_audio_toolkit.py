"""
Reusable tactile micro-foley SFX + Vox-style curiosity soundtrack toolkit
for Friday Merchant Studio (v1.1.0).

100% free, local, deterministic (48 kHz NumPy + FFmpeg).
Zero API keys, zero copyrighted music, zero paid credits.

Usage example:
    from foley_audio_toolkit import (
        SR, place, sfx_paper_flip, sfx_paper_crinkle, sfx_card_slap,
        sfx_text_write_burst, sfx_pen_write, sfx_marker_draw,
        sfx_anim_pop, sfx_whoosh_slide, sfx_eye_blink, sfx_pin_snap,
        sfx_stamp_thud, sfx_ratchet_tick, sfx_focus_lock, sfx_aha_chime,
        compose_science_soundtrack, polish_sfx_bus, two_pass_loudnorm,
    )
"""

from __future__ import annotations

import json
import math
import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 48000


def read_wav_mono(path: Path) -> np.ndarray:
    with wave.open(str(path), "rb") as w:
        assert w.getframerate() == SR, f"Expected {SR} Hz, got {w.getframerate()}"
        ch = w.getnchannels()
        arr = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        if ch > 1:
            arr = arr.reshape(-1, ch).mean(axis=1)
        return arr


def write_wav_mono(path: Path, samples: np.ndarray) -> None:
    pcm = (np.clip(samples, -1.0, 1.0) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def write_wav_stereo(path: Path, left: np.ndarray, right: np.ndarray) -> None:
    st = np.stack([left, right], axis=1)
    pcm = (np.clip(st, -1.0, 1.0) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def bp_noise(n: int, fast: int, slow: int, seed: int) -> np.ndarray:
    """Crisp band-passed noise preserving tactile paper & pen texture up to ~6 kHz."""
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n).astype(np.float32)
    hi = np.convolve(x, np.ones(fast, dtype=np.float32) / fast, mode="same")
    lo = np.convolve(x, np.ones(slow, dtype=np.float32) / slow, mode="same")
    out = hi - lo
    return out / (np.max(np.abs(out)) + 1e-6)


def place(buf: np.ndarray, clip: np.ndarray, start_s: float, gain: float = 1.0) -> None:
    i0 = max(0, int(round(start_s * SR)))
    i1 = min(len(buf), i0 + len(clip))
    if i1 > i0:
        buf[i0:i1] += clip[: i1 - i0] * gain


# ---------------- 1. PAPER SOUNDS ----------------

def sfx_paper_flip(dur: float = 0.34, seed: int = 10) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    body = bp_noise(n, 4, 26, seed) * (np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.15)
    snap = bp_noise(n, 2, 10, seed + 1) * np.exp(-((t - 0.11) ** 2) / (2 * 0.016 ** 2))
    tail = bp_noise(n, 6, 36, seed + 2) * np.exp(-((t - 0.24) ** 2) / (2 * 0.032 ** 2))
    return (body * 0.58 + snap * 0.72 + tail * 0.38).astype(np.float32) * 0.42


def sfx_paper_crinkle(dur: float = 0.22, seed: int = 15) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    rng = np.random.default_rng(seed)
    bursts = np.zeros(n, dtype=np.float32)
    for k in range(5):
        c = 0.025 + k * 0.038 + float(rng.uniform(-0.008, 0.008))
        bursts += np.exp(-((t - c) ** 2) / (2 * 0.006 ** 2))
    return (bp_noise(n, 2, 12, seed + 2) * bursts).astype(np.float32) * 0.34


def sfx_card_slap(dur: float = 0.14, seed: int = 18) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    thump = np.sin(2 * np.pi * (190 * np.exp(-t * 28) + 65) * t) * np.exp(-t * 42)
    slap = bp_noise(n, 3, 18, seed) * np.exp(-t * 58)
    return (thump * 0.58 + slap * 0.65).astype(np.float32) * 0.40


# ---------------- 2. TEXT-WRITTEN / MARKER SOUNDS ----------------

def sfx_text_write_burst(dur: float = 0.34, taps: int = 6, base_pitch: float = 1350.0, seed: int = 20) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = int(SR * dur)
    out = np.zeros(n, dtype=np.float32)
    for k in range(taps):
        t0 = k * (dur / max(1, taps)) + float(rng.uniform(-0.004, 0.004))
        i0 = max(0, int(t0 * SR))
        ln = min(int(0.032 * SR), n - i0)
        if ln <= 4:
            continue
        tl = np.linspace(0, ln / SR, ln, endpoint=False)
        pitch = base_pitch * float(rng.uniform(0.90, 1.15))
        click = np.sin(2 * np.pi * pitch * tl) * np.exp(-tl * 165.0)
        clack = bp_noise(ln, 2, 10, seed + k * 7) * np.exp(-tl * 210.0)
        out[i0:i0 + ln] += (click * 0.45 + clack * 0.72) * float(rng.uniform(0.70, 1.0))
    return out.astype(np.float32) * 0.32


def sfx_pen_write(dur: float = 0.52, strokes: int = 4, seed: int = 30) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    mod = np.zeros(n, dtype=np.float32)
    for k in range(strokes):
        c = (k + 0.5) * (dur / strokes)
        w = (dur / strokes) * float(rng.uniform(0.28, 0.38))
        mod += np.exp(-((t - c) ** 2) / (2 * w ** 2))
    return (bp_noise(n, 2, 11, seed + 1) * np.clip(mod, 0, 1)).astype(np.float32) * 0.28


def sfx_marker_draw(dur: float = 0.55, seed: int = 35) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    tex = bp_noise(n, 3, 18, seed)
    wob = 0.65 + 0.35 * np.sin(2 * np.pi * 16 * t)
    env = np.minimum(t / 0.03, 1.0) * np.minimum((dur - t) / 0.05, 1.0)
    return (tex * wob * env).astype(np.float32) * 0.34


# ---------------- 3. ANIMATION & PSYCHOLOGICAL CUES ----------------

def sfx_anim_pop(f0: float = 280.0, f1: float = 760.0, dur: float = 0.11) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    freq = f0 + (f1 - f0) * (1.0 - np.exp(-t * 36.0))
    return (np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.minimum(t / 0.005, 1.0) * np.exp(-t * 38.0)).astype(np.float32) * 0.34


def sfx_whoosh_slide(dur: float = 0.42, up: bool = True, seed: int = 40) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    noise = bp_noise(n, 3, 22, seed)
    f_sweep = np.linspace(220, 620, n) if up else np.linspace(620, 220, n)
    tone = np.sin(2 * np.pi * np.cumsum(f_sweep) / SR) * 0.16
    env = np.sin(np.pi * t / dur) ** 1.65
    return ((noise * 0.72 + tone) * env).astype(np.float32) * 0.36


def sfx_eye_blink(dur: float = 0.16, seed: int = 45) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    flutter = bp_noise(n, 3, 18, seed) * np.sin(np.pi * t / dur) ** 2.0
    dip = 540.0 - 220.0 * np.sin(np.pi * t / dur)
    blip = np.sin(2 * np.pi * np.cumsum(dip) / SR) * np.sin(np.pi * t / dur) ** 1.8 * 0.32
    return (flutter * 0.58 + blip).astype(np.float32) * 0.36


def sfx_pin_snap(dur: float = 0.08, seed: int = 50) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    ping = np.sin(2 * np.pi * 2150 * t) * np.exp(-t * 95)
    pop = bp_noise(n, 2, 10, seed) * np.exp(-t * 170)
    return (ping * 0.48 + pop * 0.65).astype(np.float32) * 0.34


def sfx_stamp_thud(dur: float = 0.25, seed: int = 55) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    freq = 148 * np.exp(-t * 16) + 48
    body = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t * 20)
    smack = bp_noise(n, 3, 16, seed) * np.exp(-t * 92)
    return (body * 0.85 + smack * 0.55).astype(np.float32) * 0.48


def sfx_ratchet_tick(pitch: float = 950.0, dur: float = 0.045, seed: int = 60) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    p = np.sin(2 * np.pi * pitch * t) * np.exp(-t * 130)
    c = bp_noise(n, 2, 8, seed) * np.exp(-t * 220)
    return (p * 0.52 + c * 0.62).astype(np.float32) * 0.30


def sfx_focus_lock(dur: float = 0.12) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    b1 = np.sin(2 * np.pi * 1480 * t) * np.exp(-((t - 0.018) ** 2) / (2 * 0.007 ** 2))
    b2 = np.sin(2 * np.pi * 1980 * t) * np.exp(-((t - 0.072) ** 2) / (2 * 0.008 ** 2))
    return (b1 * 0.50 + b2 * 0.62).astype(np.float32) * 0.28


def sfx_aha_chime(dur: float = 1.10) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    att = np.minimum(t / 0.010, 1.0)
    c = (
        0.48 * np.sin(2 * np.pi * 587.33 * t) * np.exp(-t * 3.4)
        + 0.36 * np.sin(2 * np.pi * 880.00 * t) * np.exp(-t * 4.0)
        + 0.20 * np.sin(2 * np.pi * 1174.66 * t) * np.exp(-t * 5.2)
    )
    return (c * att).astype(np.float32) * 0.32


# ---------------- 4. VOX-STYLE CURIOSITY SOUNDTRACK ----------------

def compose_science_soundtrack(total_dur: float, bpm: float = 112.0) -> tuple[np.ndarray, np.ndarray]:
    """Original copyright-free stereo curiosity track (Dm9 -> Bbmaj7 -> Fmaj7 -> C6)."""
    n = int(math.ceil(total_dur * SR))
    t = np.linspace(0, total_dur, n, endpoint=False)
    beat = 60.0 / bpm
    bar = beat * 4.0
    step = beat / 2.0

    left = np.zeros(n, dtype=np.float32)
    right = np.zeros(n, dtype=np.float32)

    chords = [
        [146.83, 220.00, 261.63, 329.63, 349.23],
        [116.54, 174.61, 220.00, 293.66],
        [174.61, 220.00, 261.63, 329.63],
        [130.81, 196.00, 220.00, 329.63],
    ]
    basses = [73.42, 58.27, 87.31, 65.41]
    arps = [
        [293.66, 349.23, 440.00, 523.25, 440.00, 349.23, 329.63, 440.00],
        [293.66, 349.23, 440.00, 587.33, 440.00, 349.23, 293.66, 349.23],
        [261.63, 329.63, 349.23, 523.25, 440.00, 349.23, 329.63, 261.63],
        [261.63, 329.63, 392.00, 440.00, 392.00, 329.63, 293.66, 392.00],
    ]

    for b_idx in range(int(math.ceil(total_dur / bar))):
        ci = b_idx % 4
        b_start = b_idx * bar
        i0 = int(b_start * SR)
        ln = min(int(bar * SR), n - i0)
        if ln <= 0:
            break
        tl = np.linspace(0, ln / SR, ln, endpoint=False)
        pad_env = np.minimum(tl / 0.14, 1.0) * np.exp(-tl * 0.55)
        ch_l = np.zeros(ln, dtype=np.float32)
        ch_r = np.zeros(ln, dtype=np.float32)
        for j, freq in enumerate(chords[ci]):
            det = 1.0 + (j - 2) * 0.0012
            tl_s = np.sin(2 * np.pi * freq * tl) + 0.18 * np.sin(2 * np.pi * 2 * freq * tl) * np.exp(-tl * 2.5)
            tr_s = np.sin(2 * np.pi * (freq * det) * tl) + 0.18 * np.sin(2 * np.pi * 2 * freq * tl) * np.exp(-tl * 2.5)
            pan = 0.35 + 0.30 * (j / max(1, len(chords[ci]) - 1))
            ch_l += tl_s * (1.0 - pan * 0.45)
            ch_r += tr_s * (0.55 + pan * 0.45)
        left[i0:i0 + ln] += ch_l * pad_env * 0.068
        right[i0:i0 + ln] += ch_r * pad_env * 0.068

        for bt in (0, 2):
            bi = int((b_start + bt * beat) * SR)
            bln = min(int(0.65 * SR), n - bi)
            if bln > 0:
                btl = np.linspace(0, bln / SR, bln, endpoint=False)
                bf = basses[ci]
                bsig = np.sin(2 * np.pi * bf * btl) + 0.28 * np.sin(2 * np.pi * 2 * bf * btl) * np.exp(-btl * 6.0)
                benv = np.minimum(btl / 0.015, 1.0) * np.exp(-btl * 4.2)
                g = 0.20 if bt == 0 else 0.14
                left[bi:bi + bln] += bsig * benv * g
                right[bi:bi + bln] += bsig * benv * g

        for s_idx, mf in enumerate(arps[ci]):
            mi = int((b_start + s_idx * step) * SR)
            mln = min(int(0.32 * SR), n - mi)
            if mln > 0:
                mtl = np.linspace(0, mln / SR, mln, endpoint=False)
                msig = np.sin(2 * np.pi * mf * mtl) + 0.22 * np.sin(2 * np.pi * 4.0 * mf * mtl) * np.exp(-mtl * 35.0)
                menv = np.minimum(mtl / 0.005, 1.0) * np.exp(-mtl * 9.5)
                acc = 0.095 if s_idx % 2 == 0 else 0.058
                left[mi:mi + mln] += msig * menv * acc * (0.85 if s_idx % 2 == 0 else 0.45)
                right[mi:mi + mln] += msig * menv * acc * (0.45 if s_idx % 2 == 0 else 0.85)

        for s_idx in range(8):
            si = int((b_start + s_idx * step) * SR)
            sln = min(int(0.055 * SR), n - si)
            if sln > 0:
                stl = np.linspace(0, sln / SR, sln, endpoint=False)
                sh = bp_noise(sln, 2, 7, 900 + b_idx * 17 + s_idx) * np.exp(-stl * 65.0)
                g = 0.024 if s_idx % 2 == 1 else 0.014
                left[si:si + sln] += sh * g * (0.7 if s_idx % 2 else 1.0)
                right[si:si + sln] += sh * g * (1.0 if s_idx % 2 else 0.7)
            if s_idx in (0, 4):
                kln = min(int(0.14 * SR), n - si)
                if kln > 0:
                    ktl = np.linspace(0, kln / SR, kln, endpoint=False)
                    kf = 108.0 * np.exp(-ktl * 26.0) + 46.0
                    kick = np.sin(2 * np.pi * np.cumsum(kf) / SR) * np.exp(-ktl * 24.0)
                    left[si:si + kln] += kick * 0.14
                    right[si:si + kln] += kick * 0.14

    fade_in = np.minimum(t / 0.45, 1.0)
    fade_out = np.minimum((total_dur - t) / 1.15, 1.0)
    lift = np.where(t > total_dur - 2.4, 1.0 + 0.45 * ((t - (total_dur - 2.4)) / 2.4), 1.0)
    return (left * fade_in * fade_out * lift).astype(np.float32), (right * fade_in * fade_out * lift).astype(np.float32)


# ---------------- 5. BROADCAST BUS & TWO-PASS -14 LUFS MASTERING ----------------

def polish_sfx_bus(sfx_raw_wav: Path, sfx_out_wav: Path) -> None:
    """Keep crisp paper & text texture up to 6.8 kHz while taming spikes."""
    subprocess.run([
        "ffmpeg", "-y", "-i", str(sfx_raw_wav),
        "-af", "highpass=f=75,lowpass=f=6800,acompressor=threshold=-16dB:ratio=2.2:attack=5:release=60",
        "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le",
        str(sfx_out_wav),
    ], check=True, capture_output=True, text=True)


def two_pass_loudnorm(premix_wav: Path, out_wav: Path, target_i: float = -14.0, target_tp: float = -1.2, lra: float = 7.0) -> None:
    """Exact two-pass broadcast loudnorm (hits target LUFS within ~0.1 LU)."""
    p1 = subprocess.run([
        "ffmpeg", "-y", "-i", str(premix_wav),
        "-af", f"loudnorm=I={target_i}:TP={target_tp}:LRA={lra}:print_format=json",
        "-f", "null", "-",
    ], check=True, capture_output=True, text=True)
    stats = json.loads(p1.stderr[p1.stderr.rfind("{"):p1.stderr.rfind("}") + 1])
    af = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={lra}:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )
    subprocess.run([
        "ffmpeg", "-y", "-i", str(premix_wav),
        "-af", af,
        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le",
        str(out_wav),
    ], check=True, capture_output=True, text=True)
