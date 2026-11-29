"""
Program Name: Neon Space Shooter - Track 2
Author: Colin Lee
Purpose: Manage custom alien sprites, movement,and screen edge detection.
Starter Code Links: https://github.com/clee0106/alien_Invasion_starter/pull/4
Date Updated: November 29, 2026
"""

from pathlib import Path

import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        image_path = Path(__file__).resolve().parent / "Assets" / "images" / "enemy_4.png"
        self.image = pygame.image.load(str(image_path))
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if alien is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        """Move the alien to the right or left."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x