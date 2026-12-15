"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Display and animate original custom laser artwork.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Represent a moving neon laser projectile."""

    def __init__(self, game):
        """Create a projectile using the shared laser art at the game's ship nose."""
        super().__init__()
        self.settings = game.settings
        self.screen = game.screen
        self.image = game.arsenal.image
        self.rect = self.image.get_rect()
        self.rect.midbottom = game.ship.rect.midtop
        self.y = float(self.rect.y)

    def update(self):
        """Move the laser upward."""
        self.y -= self.settings.bullet_speed
        self.rect.y = round(self.y)

    def draw_bullet(self):
        """Draw the laser sprite."""
        self.screen.blit(self.image, self.rect)
