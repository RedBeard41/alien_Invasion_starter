"""
Program Name: Neon Space Shooter - Track 2
Author: Colin Lee
Purpose: Create animated explosion effects when aliens are destroyed by the player's lasers.
Starter Code Links: Original custom module; no starter code used.
Date Updated: November 29, 2026
"""


import pygame


class Explosion(pygame.sprite.Sprite):
    """Represent an expanding and fading explosion."""

    def __init__(self, center):
        """Initialize the explosion at an alien's position."""
        super().__init__()

        self.center = center
        self.frame = 0
        self.duration = 20

        self.image = pygame.Surface((80, 80), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=center)

    def update(self):
        """Expand and fade the explosion until it disappears."""
        self.frame += 1

        if self.frame >= self.duration:
            self.kill()
            return

        self.image.fill((0, 0, 0, 0))

        radius = 5 + self.frame
        alpha = int(255 * (1 - self.frame / self.duration))

        pygame.draw.circle(
            self.image, (255, 100, 0, alpha), (40, 40), radius
        )

        pygame.draw.circle(
            self.image, (255, 220, 50, alpha), (40, 40), radius // 2
        )