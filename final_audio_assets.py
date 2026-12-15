"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Synthesize the original menu blip and both looping arcade themes.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""

from array import array
import math
from pathlib import Path
import random
import sys
import wave


SOUND_DIR = Path(__file__).resolve().parent / "Assets" / "sound"
RATE = 22050

# Pitch numbers use the MIDI convention, where 69 is A at 440 Hz.
GAMEPLAY_HARMONY = (
    (42, (57, 61, 64, 66)),  # F-sharp minor seventh
    (38, (57, 61, 62, 66)),  # D major seventh
    (35, (57, 59, 62, 66)),  # B minor seventh
    (40, (56, 59, 62, 64)),  # E dominant seventh
)
# Each entry gives the starting beat, pitch, and length in beats.
GAMEPLAY_MELODY = (
    ((0.5, 73, 0.38), (1, 76, 0.38), (1.5, 78, 0.68), (3, 73, 0.76)),
    ((0, 69, 0.65), (1, 73, 0.36), (1.5, 76, 0.85), (3, 74, 0.52)),
    ((0.5, 71, 0.38), (1, 74, 0.38), (1.5, 78, 0.65), (2.5, 81, 0.82)),
    ((0, 80, 0.65), (1, 76, 0.35), (1.5, 74, 0.9), (3, 71, 0.52)),
    ((0, 73, 0.38), (0.5, 76, 0.38), (1, 78, 0.78), (2.5, 81, 0.88)),
    ((0.5, 78, 0.36), (1, 76, 0.36), (1.5, 73, 0.72), (3, 69, 0.54)),
    ((0, 71, 0.37), (0.5, 74, 0.38), (1, 78, 0.38), (1.5, 81, 1.08)),
    ((0, 80, 0.75), (1, 76, 0.45), (2, 74, 0.4), (2.5, 71, 0.63),
     (3.5, 73, 0.61)),
)
ENDGAME_HARMONY = (
    (42, (54, 57, 61, 64)),  # F-sharp minor seventh
    (38, (54, 57, 61, 62)),  # D major seventh
    (45, (52, 57, 61, 71)),  # A major with added ninth
    (37, (52, 56, 59, 61)),  # C-sharp minor seventh
)
ENDGAME_MELODY = (
    ((0.5, 78, 1.4), (2.25, 76, 1.3)),
    ((0.25, 73, 1.2), (2.5, 69, 1.05)),
    ((0.5, 71, 1.35), (2, 76, 1.75)),
    ((0.75, 73, 1.6), (2.75, 68, 1.0)),
)


def mix_note(timeline, start, duration, pitch, gain, brightness, attack, release):
    """Mix a smooth note with three harmonics into a circular sample buffer.

    Times are in seconds, pitch is a MIDI note, and gain and brightness control
    amplitude and harmonics. Attack and release shape the note's two edges.
    """
    offset = round(start * RATE)
    count = round(duration * RATE)
    attack_samples = max(1, round(attack * RATE))
    release_samples = max(1, round(release * RATE))
    phase_step = math.tau * 440 * 2 ** ((pitch - 69) / 12) / RATE
    for index in range(count):
        envelope = min(1, index / attack_samples, (count - index) / release_samples)
        phase = index * phase_step
        harmonics = math.sin(phase * 2) * 0.25 + math.sin(phase * 3) * 0.12
        # Wrap late notes and echoes so their tails connect across the loop seam.
        timeline[(offset + index) % len(timeline)] += (
            gain * envelope * (math.sin(phase) + brightness * harmonics)
        )


def mix_drum(timeline, start, gain, kick, noise):
    """Add a short pitch-dropping kick or a filtered-noise offbeat tick."""
    offset = round(start * RATE)
    duration = 0.15 if kick else 0.045
    previous_noise = 0
    for index in range(round(duration * RATE)):
        t = index / RATE
        envelope = min(1, t / 0.003) * (1 - t / duration) ** 3
        if kick:
            phase = math.tau * (52 * t + 1.5 * (1 - math.exp(-40 * t)))
            sound = math.sin(phase)
        else:
            random_value = noise.uniform(-1, 1)
            sound = (random_value - previous_noise) * 0.5
            previous_noise = random_value
        timeline[(offset + index) % len(timeline)] += gain * envelope * sound


def build_gameplay():
    """Return an eight-bar arcade loop with bass, pads, drums, and a moving lead."""
    beat = 60 / 128
    timeline = [0.0] * round(32 * beat * RATE)
    noise = random.Random(2026)
    for bar, melody in enumerate(GAMEPLAY_MELODY):
        start = bar * 4 * beat
        bass, chord = GAMEPLAY_HARMONY[bar % len(GAMEPLAY_HARMONY)]
        for pitch in chord:
            mix_note(timeline, start, 3.98 * beat, pitch, 0.028, 0.35, 0.14, 0.32)
        for offset, interval in ((0, 0), (0.75, 12), (1.5, 0), (2, 7), (2.75, 0), (3.5, 12)):
            mix_note(timeline, start + offset * beat, 0.43 * beat,
                     bass + interval, 0.17, 0.85, 0.009, 0.12)
        for offset in range(4):
            mix_drum(timeline, start + offset * beat, 0.12, True, noise)
            mix_drum(timeline, start + (offset + 0.5) * beat, 0.052, False, noise)
        for offset, pitch, length in melody:
            mix_note(timeline, start + offset * beat, length * beat,
                     pitch, 0.125, 0.95, 0.016, 0.13)
            mix_note(timeline, start + (offset + 0.75) * beat, length * beat,
                     pitch, 0.023, 0.5, 0.035, 0.16)
    return timeline


def build_endgame():
    """Return a slower four-bar loop with low synth chords and echoed melody."""
    beat = 60 / 82
    timeline = [0.0] * round(16 * beat * RATE)
    for bar, ((bass, chord), melody) in enumerate(zip(ENDGAME_HARMONY, ENDGAME_MELODY)):
        start = bar * 4 * beat
        mix_note(timeline, start, 4.22 * beat, bass, 0.15, 0.14, 0.35, 0.77)
        for pitch in chord:
            mix_note(timeline, start, 4.3 * beat, pitch, 0.06, 0.32, 0.48, 0.85)
        for offset, pitch, length in melody:
            mix_note(timeline, start + offset * beat, length * beat,
                     pitch, 0.15, 0.54, 0.029, 0.55)
            mix_note(timeline, start + (offset + 0.75) * beat, length * beat,
                     pitch, 0.044, 0.30, 0.08, 0.54)
    return timeline


def build_click():
    """Return a brief, two-tone arcade confirmation with a soft tail."""
    timeline = [0.0] * round(0.10 * RATE)
    mix_note(timeline, 0, 0.045, 77, 0.43, 1.5, 0.005, 0.034)
    mix_note(timeline, 0.026, 0.071, 84, 0.38, 1.0, 0.006, 0.060)
    return timeline


def write_wav(path, timeline):
    """Write mono 16-bit PCM to path, scaling down only to prevent clipping."""
    peak = max(0.84, max(map(abs, timeline)))
    samples = array("h", (round(32767 * frame * 0.84 / peak) for frame in timeline))
    if sys.byteorder == "big":
        samples.byteswap()
    with wave.open(str(path), "wb") as output:
        output.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        output.writeframes(samples.tobytes())


def generate_assets():
    """Regenerate the three final WAV files without touching milestone assets."""
    SOUND_DIR.mkdir(parents=True, exist_ok=True)
    write_wav(SOUND_DIR / "neon_click.wav", build_click())
    write_wav(SOUND_DIR / "neon_gameplay.wav", build_gameplay())
    write_wav(SOUND_DIR / "neon_game_over.wav", build_endgame())


if __name__ == "__main__":
    generate_assets()
