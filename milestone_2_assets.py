"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Draw neon alien frames and synthesize the alien explosion.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
from array import array
import math
from pathlib import Path
import random
import wave

import pygame

ASSETS = Path(__file__).resolve().parent / "Assets"


def draw_alien(raised):
    """Draw a magenta invader with either raised or lowered wing tips."""
    sprite = pygame.Surface((44, 38), pygame.SRCALPHA)
    tip = 7 if raised else 25
    hull = [(2, tip), (13, 16), (17, 6), (27, 6), (31, 16),
            (41, tip), (37, 28), (27, 29), (22, 36), (17, 29), (6, 28)]
    pygame.draw.polygon(sprite, (52, 13, 81), hull)
    pygame.draw.polygon(sprite, (255, 65, 199), hull, 2)
    pygame.draw.line(sprite, (190, 101, 255), (9, 24), (35, 24), 2)
    pygame.draw.circle(sprite, (255, 223, 243), (17, 18), 3)
    pygame.draw.circle(sprite, (255, 223, 243), (27, 18), 3)
    pygame.draw.circle(sprite, (255, 159, 71), (22, 29), 2 if raised else 3)
    return sprite


def generate_assets():
    """Write reproducible two-frame art and a short synthesized explosion."""
    for index, raised in enumerate((True, False), start=1):
        pygame.image.save(draw_alien(raised), str(ASSETS / "images" / f"neon_alien_{index}.png"))

    rate = 44100
    duration = 0.32
    noise = random.Random(2026)
    samples = array("h")
    phase = 0.0
    for index in range(round(rate * duration)):
        progress = index / (rate * duration)
        phase += math.tau * (220 - 160 * progress) / rate
        envelope = min(1, index / 100) * (1 - progress) ** 3
        burst = 0.65 * noise.uniform(-1, 1) + 0.35 * math.sin(phase)
        samples.append(round(26000 * envelope * burst))
    with wave.open(str(ASSETS / "sound" / "neon_explosion.wav"), "wb") as output:
        output.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        output.writeframes(samples.tobytes())


if __name__ == "__main__":
    generate_assets()
