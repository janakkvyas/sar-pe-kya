#!/usr/bin/env python3
"""
Generate original cheerful marimba/percussion audio assets (16-bit mono 22050 Hz WAV)
using pure Python math/wave/struct. Zero external dependencies.
"""
import math
import os
import random
import struct
import wave

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
RAW_DIR = os.path.join(PROJECT_ROOT, "app", "src", "main", "res", "raw")
SR = 22050

# Note frequencies (Hz)
NOTES = {
    "C3": 130.81, "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.00, "A3": 220.00, "B3": 246.94,
    "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.00, "A4": 440.00, "B4": 493.88,
    "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99, "A5": 880.00, "B5": 987.77,
    "C6": 1046.50, "D6": 1174.66, "E6": 1318.51, "G6": 1567.98,
}


def save_wav(filename: str, samples: list[float], peak: float = 0.88) -> None:
    os.makedirs(RAW_DIR, exist_ok=True)
    path = os.path.join(RAW_DIR, filename)
    max_abs = max((abs(s) for s in samples), default=1.0)
    scale = (peak / max_abs) if max_abs > peak else 1.0
    if max_abs > 0.001 and max_abs < 0.25:
        scale = peak / max_abs

    frames = bytearray()
    for s in samples:
        v = max(-1.0, min(1.0, s * scale))
        frames += struct.pack("<h", int(v * 32767.0))

    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(frames)
    print(f"Generated {filename}: {len(samples) / SR:.2f}s ({os.path.getsize(path) / 1024.0:.1f} KB)")


def add_marimba(buf: list[float], start_s: float, freq: float, dur_s: float, amp: float, wrap: bool = False) -> None:
    n = len(buf)
    start_i = int(round(start_s * SR))
    length = int(round(dur_s * SR))
    for k in range(length):
        t = k / SR
        # Fast woody attack + warm harmonic decay
        attack = 1.0 - math.exp(-t * 260.0)
        decay = math.exp(-t * (6.2 / max(dur_s, 0.12)))
        env = attack * decay
        # Marimba fundamental + soft 4th harmonic + hint of 3rd
        sig = (
            math.sin(2.0 * math.pi * freq * t) * 0.80
            + math.sin(2.0 * math.pi * freq * 3.98 * t) * math.exp(-t * 22.0) * 0.22
            + math.sin(2.0 * math.pi * freq * 2.0 * t) * math.exp(-t * 14.0) * 0.12
        )
        idx = start_i + k
        if wrap:
            idx %= n
        elif idx >= n:
            break
        buf[idx] += sig * env * amp


def add_pluck_bass(buf: list[float], start_s: float, freq: float, dur_s: float, amp: float, wrap: bool = False) -> None:
    n = len(buf)
    start_i = int(round(start_s * SR))
    length = int(round(dur_s * SR))
    for k in range(length):
        t = k / SR
        env = (1.0 - math.exp(-t * 180.0)) * math.exp(-t * 5.2)
        sig = (
            math.sin(2.0 * math.pi * freq * t) * 0.78
            + math.sin(2.0 * math.pi * freq * 2.0 * t) * 0.22
        )
        idx = start_i + k
        if wrap:
            idx %= n
        elif idx >= n:
            break
        buf[idx] += sig * env * amp


def add_chime(buf: list[float], start_s: float, freq: float, dur_s: float, amp: float) -> None:
    n = len(buf)
    start_i = int(round(start_s * SR))
    length = int(round(dur_s * SR))
    for k in range(length):
        t = k / SR
        idx = start_i + k
        if idx >= n:
            break
        env = (1.0 - math.exp(-t * 320.0)) * math.exp(-t * (4.5 / max(dur_s, 0.15)))
        sig = (
            math.sin(2.0 * math.pi * freq * t) * 0.72
            + math.sin(2.0 * math.pi * freq * 2.0 * t) * 0.24 * math.exp(-t * 8.0)
            + math.sin(2.0 * math.pi * freq * 3.0 * t) * 0.10 * math.exp(-t * 15.0)
        )
        buf[idx] += sig * env * amp


def add_dholak_hit(buf: list[float], start_s: float, base_freq: float, dur_s: float, amp: float, wrap: bool = False) -> None:
    """Warm pitched hand-drum tap."""
    n = len(buf)
    start_i = int(round(start_s * SR))
    length = int(round(dur_s * SR))
    phase = 0.0
    for k in range(length):
        t = k / SR
        f = base_freq * (1.0 + 0.55 * math.exp(-t * 38.0))
        phase += 2.0 * math.pi * f / SR
        env = (1.0 - math.exp(-t * 450.0)) * math.exp(-t * 18.0)
        idx = start_i + k
        if wrap:
            idx %= n
        elif idx >= n:
            break
        buf[idx] += math.sin(phase) * env * amp


def add_shaker(buf: list[float], start_s: float, amp: float, rng: random.Random, wrap: bool = False) -> None:
    n = len(buf)
    start_i = int(round(start_s * SR))
    length = int(0.045 * SR)
    prev = 0.0
    for k in range(length):
        t = k / SR
        white = rng.uniform(-1.0, 1.0)
        hp = white - prev * 0.82
        prev = white
        env = math.sin(math.pi * k / length) ** 1.4
        idx = start_i + k
        if wrap:
            idx %= n
        elif idx >= n:
            break
        buf[idx] += hp * env * amp


def make_bgm_menu() -> None:
    """Cheerful relaxed festive menu loop: 104 BPM, 20 beats (~11.54s), major pentatonic."""
    bpm = 104.0
    beat = 60.0 / bpm
    beats = 24  # 6 bars of 4/4 = 13.85s (clean chord loop) -> wait let's do 4 bars (16 beats) or 5? 6 bars = 13.85s, 4 bars = 9.23s; let's do 5? No, 4/4 => 8 bars at 140? Let's do 6 bars = 13.8s or 104 BPM 5.2? Actually 120 BPM 6 bars = 12s, or 104 BPM 4 bars (9.23s) + wait 104 BPM 6 bars = 13.8s! Let's use 108 BPM 6 bars? 104 BPM 4 bars feels short, 6 bars feels rich and playful (~13.8s).
    # Use 120? No, prompt says cheerful menu, faster round loop: 104 BPM menu (16 beats=9.2s) vs 136 BPM play (16 beats=7.1s), or 20/24 beats.
    # Let's do 6 bars (24 beats) at 112 BPM = 12.86s for menu, 4 bars (16 beats) at 138 BPM = 6.96s? Let's do 136 BPM 20? No, 4 bars + 4 bars (8 bars) = 14.1s, or 6 bars at 136 = 10.6s. Actually 104 BPM 6 bars? Wait C-G-Am-F-Dm-G = 6 bars! Sounds awesome, zero fatigue.
    total_beats = 24
    n = int(round(total_beats * beat * SR))
    buf = [0.0] * n
    rng = random.Random(42)

    chords = [
        ("C3", ["C4", "E4", "G4"]),
        ("G3", ["B3", "D4", "G4"]),
        ("A3", ["C4", "E4", "A4"]),
        ("F3", ["C4", "F4", "A4"]),
        ("G3", ["D4", "G4", "B4"]),
        ("C3", ["C4", "E4", "G4"]),
    ]
    melody = [
        # bar 1 (C)
        (0.0, "E5", 0.48), (1.0, "G5", 0.48), (1.5, "E5", 0.36), (2.0, "D5", 0.45), (3.0, "C5", 0.7),
        # bar 2 (G)
        (4.0, "D5", 0.48), (5.0, "G5", 0.55), (6.0, "A5", 0.48), (7.0, "G5", 0.7),
        # bar 3 (Am)
        (8.0, "E5", 0.48), (9.0, "A5", 0.52), (10.0, "G5", 0.45), (10.5, "E5", 0.36), (11.0, "D5", 0.5),
        # bar 4 (F)
        (12.0, "C5", 0.48), (13.0, "F5", 0.52), (14.0, "E5", 0.45), (15.0, "C5", 0.65),
        # bar 5 (G)
        (16.0, "D5", 0.45), (16.5, "E5", 0.35), (17.0, "G5", 0.55), (18.0, "A5", 0.48), (19.0, "B5", 0.6),
        # bar 6 (C resolve back to beat 0)
        (20.0, "C6", 0.7), (21.0, "G5", 0.48), (22.0, "E5", 0.48), (23.0, "D5", 0.45),
    ]

    for bar, (bass, triad) in enumerate(chords):
        t0 = bar * 4.0 * beat
        add_pluck_bass(buf, t0, NOTES[bass], beat * 1.4, 0.24, wrap=True)
        add_pluck_bass(buf, t0 + 2.0 * beat, NOTES[bass] * 1.5, beat * 0.9, 0.16, wrap=True)
        for off in (0.5, 1.5, 2.5, 3.5):
            for note in triad:
                add_marimba(buf, t0 + off * beat, NOTES[note], beat * 0.45, 0.055, wrap=True)
        # Soft dholak groove
        add_dholak_hit(buf, t0, 115.0, 0.18, 0.14, wrap=True)
        add_dholak_hit(buf, t0 + 1.5 * beat, 185.0, 0.12, 0.09, wrap=True)
        add_dholak_hit(buf, t0 + 2.0 * beat, 115.0, 0.18, 0.11, wrap=True)
        add_dholak_hit(buf, t0 + 3.0 * beat, 195.0, 0.12, 0.10, wrap=True)
        for s in range(8):
            add_shaker(buf, t0 + s * 0.5 * beat, 0.028 if s % 2 else 0.045, rng, wrap=True)

    for b, note, dur in melody:
        add_marimba(buf, b * beat, NOTES[note], dur * beat * 1.25, 0.23, wrap=True)

    save_wav("bgm_menu.wav", buf, peak=0.72)


def make_bgm_play() -> None:
    """Faster playful round loop: 136 BPM, 4 bars (16 beats ~= 7.06s)."""
    bpm = 136.0
    beat = 60.0 / bpm
    total_beats = 16
    n = int(round(total_beats * beat * SR))
    buf = [0.0] * n
    rng = random.Random(108)

    chords = [
        ("C3", ["C4", "E4", "G4"]),
        ("F3", ["C4", "F4", "A4"]),
        ("G3", ["D4", "G4", "B4"]),
        ("C3", ["C4", "E4", "G4"]),
    ]
    melody = [
        (0.0, "G5"), (0.5, "E5"), (1.0, "G5"), (1.5, "A5"), (2.0, "G5"), (3.0, "E5"),
        (4.0, "A5"), (4.5, "F5"), (5.0, "A5"), (5.5, "C6"), (6.0, "A5"), (7.0, "F5"),
        (8.0, "B5"), (8.5, "G5"), (9.0, "D5"), (9.5, "G5"), (10.0, "B5"), (11.0, "A5"),
        (12.0, "G5"), (12.5, "E5"), (13.0, "C5"), (13.5, "E5"), (14.0, "G5"), (15.0, "D5"),
    ]
    for bar, (bass, triad) in enumerate(chords):
        t0 = bar * 4.0 * beat
        for b in range(4):
            freq = NOTES[bass] if b % 2 == 0 else NOTES[bass] * 1.498
            add_pluck_bass(buf, t0 + b * beat, freq, beat * 0.65, 0.23, wrap=True)
            add_dholak_hit(buf, t0 + b * beat, 125.0 if b % 2 == 0 else 210.0, 0.14, 0.15 if b % 2 == 0 else 0.11, wrap=True)
        for off in (0.5, 1.5, 2.5, 3.5):
            for note in triad:
                add_marimba(buf, t0 + off * beat, NOTES[note], beat * 0.35, 0.06, wrap=True)
        for s in range(8):
            add_shaker(buf, t0 + s * 0.5 * beat, 0.05 if s % 2 == 0 else 0.032, rng, wrap=True)

    for b, note in melody:
        add_marimba(buf, b * beat, NOTES[note], beat * 0.58, 0.24, wrap=True)

    save_wav("bgm_play.wav", buf, peak=0.72)


def make_sfx_correct() -> None:
    buf = [0.0] * int(0.62 * SR)
    add_chime(buf, 0.00, NOTES["C5"], 0.25, 0.5)
    add_chime(buf, 0.08, NOTES["E5"], 0.30, 0.55)
    add_chime(buf, 0.16, NOTES["G5"], 0.36, 0.6)
    add_chime(buf, 0.24, NOTES["C6"], 0.38, 0.65)
    save_wav("sfx_correct.wav", buf, peak=0.88)


def make_sfx_pass() -> None:
    buf = [0.0] * int(0.42 * SR)
    add_marimba(buf, 0.00, NOTES["F4"], 0.20, 0.65)
    add_marimba(buf, 0.12, NOTES["C4"], 0.28, 0.60)
    save_wav("sfx_pass.wav", buf, peak=0.82)


def make_sfx_countdown() -> None:
    buf = [0.0] * int(0.18 * SR)
    add_marimba(buf, 0.00, NOTES["G5"], 0.15, 0.8)
    add_dholak_hit(buf, 0.00, 240.0, 0.08, 0.22)
    save_wav("sfx_countdown.wav", buf, peak=0.85)


def make_sfx_go() -> None:
    buf = [0.0] * int(0.55 * SR)
    add_chime(buf, 0.00, NOTES["G4"], 0.18, 0.55)
    add_chime(buf, 0.09, NOTES["C5"], 0.20, 0.6)
    add_chime(buf, 0.18, NOTES["E5"], 0.22, 0.65)
    add_chime(buf, 0.27, NOTES["G5"], 0.28, 0.72)
    save_wav("sfx_go.wav", buf, peak=0.90)


def make_sfx_last_five() -> None:
    buf = [0.0] * int(0.28 * SR)
    add_marimba(buf, 0.00, NOTES["A5"], 0.11, 0.75)
    add_marimba(buf, 0.11, NOTES["C6"], 0.14, 0.82)
    save_wav("sfx_last_five.wav", buf, peak=0.88)


def make_sfx_round_end() -> None:
    buf = [0.0] * int(1.35 * SR)
    for t, note in [(0.00, "C5"), (0.11, "E5"), (0.22, "G5"), (0.33, "C6")]:
        add_marimba(buf, t, NOTES[note], 0.35, 0.55)
    # Warm celebratory final chord
    for note, amp in [("C5", 0.36), ("E5", 0.30), ("G5", 0.32), ("C6", 0.34), ("E6", 0.16)]:
        add_chime(buf, 0.48, NOTES[note], 0.85, amp)
    add_dholak_hit(buf, 0.48, 120.0, 0.25, 0.32)
    save_wav("sfx_round_end.wav", buf, peak=0.90)


if __name__ == "__main__":
    make_bgm_menu()
    make_bgm_play()
    make_sfx_correct()
    make_sfx_pass()
    make_sfx_countdown()
    make_sfx_go()
    make_sfx_last_five()
    make_sfx_round_end()
