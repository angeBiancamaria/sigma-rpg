from pathlib import Path
import math
import random
import wave
import struct

RATE = 22050
ROOT = Path(__file__).resolve().parents[1]
MUSIC = ROOT / "assets/audio/music"
SFX = ROOT / "assets/audio/sfx"

MUSIC.mkdir(parents=True, exist_ok=True)
SFX.mkdir(parents=True, exist_ok=True)

rng = random.Random(42)


def frequency(note):
    return 440 * 2 ** ((note - 69) / 12)


def save(path, samples):
    peak = max(1.0, max(abs(s) for s in samples))

    data = b"".join(
        struct.pack("<h", int(s / peak * 28000))
        for s in samples
    )

    with wave.open(str(path), "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(RATE)
        file.writeframes(data)

    print("Generated:", path.name)


def add_note(buffer, start, duration, note,
             volume, style="square"):

    f = frequency(note)
    offset = int(start * RATE)
    length = int(duration * RATE)

    for i in range(length):
        if offset + i >= len(buffer):
            break

        t = i / RATE

        env = min(1.0, t / 0.015)
        env *= min(1.0, (duration - t) / 0.045)

        angle = 2 * math.pi * f * t

        if style == "square":
            value = 1 if math.sin(angle) >= 0 else -1
        elif style == "triangle":
            value = 2 / math.pi * math.asin(math.sin(angle))
        else:
            value = math.sin(angle)

        buffer[offset + i] += value * env * volume


def add_drum(buffer, start, volume, kick=True):
    offset = int(start * RATE)
    length = int(0.13 * RATE)

    for i in range(length):
        if offset + i >= len(buffer):
            break

        t = i / RATE
        env = math.exp(-t * 35)

        if kick:
            value = math.sin(
                2 * math.pi * (110 * t - 250 * t * t)
            )
        else:
            value = rng.uniform(-1, 1)

        buffer[offset + i] += value * env * volume


def generate_track(name, bpm, roots, melody,
                   percussion=True):

    beat = 60 / bpm
    steps = len(melody)
    duration = steps * beat / 2

    buffer = [0.0] * int(duration * RATE)

    for i, note in enumerate(melody):
        start = i * beat / 2
        root = roots[(i // 8) % len(roots)]

        if note > 0:
            add_note(
                buffer, start, beat * 0.44,
                note, 0.19
            )

        if i % 2 == 0:
            add_note(
                buffer, start, beat * 0.84,
                root - 12, 0.23, "triangle"
            )

        arp = root + [0, 3, 7, 12][i % 4]

        add_note(
            buffer, start, beat * 0.42,
            arp, 0.075, "triangle"
        )

        if percussion:
            if i % 4 == 0:
                add_drum(buffer, start, 0.28)
            elif i % 4 == 2:
                add_drum(buffer, start, 0.15, False)

    save(MUSIC / f"{name}.wav", buffer)


generate_track(
    "menu", 100,
    [48, 44, 46, 43],
    [
        60, 67, 63, 67, 70, 67, 63, 0,
        60, 63, 68, 63, 72, 68, 63, 0,
        62, 65, 70, 65, 74, 70, 65, 0,
        59, 62, 67, 62, 71, 67, 62, 0,
    ],
    False
)

generate_track(
    "battle", 150,
    [45, 41, 43, 40],
    [
        69, 69, 72, 76, 74, 72, 69, 67,
        65, 65, 69, 72, 74, 72, 69, 65,
        67, 70, 74, 77, 74, 70, 67, 70,
        64, 68, 71, 76, 74, 71, 68, 64,
        69, 72, 76, 81, 79, 76, 72, 69,
        65, 69, 72, 77, 76, 72, 69, 65,
        67, 70, 74, 79, 77, 74, 70, 67,
        68, 71, 76, 80, 76, 71, 68, 0,
    ]
)

generate_track(
    "clash", 180,
    [38, 41, 43, 45],
    [
        62, 69, 74, 69, 77, 74, 81, 77,
        65, 72, 77, 72, 80, 77, 84, 80,
        67, 74, 79, 74, 82, 79, 86, 82,
        69, 76, 81, 76, 84, 81, 88, 81,
    ]
)

generate_track(
    "victory", 140,
    [48, 55],
    [
        60, 64, 67, 72,
        76, 79, 84, 84,
        79, 76, 72, 76,
        79, 84, 84, 0,
    ]
)

generate_track(
    "defeat", 75,
    [45, 40],
    [
        69, 0, 67, 0,
        65, 0, 64, 0,
        60, 0, 57, 0,
        52, 0, 0, 0,
    ],
    False
)


def generate_sfx(name, duration, start_f,
                 end_f, noise=0.0):

    samples = []
    phase = 0.0
    count = int(duration * RATE)

    for i in range(count):
        progress = i / count
        f = start_f + (end_f - start_f) * progress

        phase += 2 * math.pi * f / RATE

        env = min(1.0, progress * 35)
        env *= (1 - progress) ** 1.5

        tone = math.sin(phase)
        extra = rng.uniform(-1, 1) * noise

        samples.append((tone + extra) * env * 0.7)

    save(SFX / f"{name}.wav", samples)


generate_sfx("select", 0.09, 550, 850)
generate_sfx("physical", 0.22, 210, 45, 0.8)
generate_sfx("aura", 0.36, 180, 850, 0.1)
generate_sfx("heal", 0.45, 350, 1250)
generate_sfx("critical", 0.35, 1000, 1800, 0.1)
generate_sfx("clash", 0.60, 280, 35, 1.0)

print("\nABSOLUTE MUSIC ACQUIRED!")
