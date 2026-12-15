"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Create and manage custom neon lasers.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
import pygame
from bullet import Bullet


class ShipArsenal:
    """Manage active player projectiles."""

    def __init__(self, game):
        """Keep the game and prepare the reusable laser image and sprite group."""
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()
        image = pygame.image.load(str(self.settings.bullet_file)).convert_alpha()
        size = (self.settings.bullet_width, self.settings.bullet_height)
        self.image = pygame.transform.smoothscale(image, size)

    def update_arsenal(self):
        """Move lasers and remove those outside the display."""
        self.arsenal.update()
        self._remove_bullets_offscreen()

    def _remove_bullets_offscreen(self):
        """Discard projectiles after they have passed the top of the playfield."""
        for bullet in self.arsenal.sprites():
            if bullet.rect.bottom <= self.game.arena.top:
                self.arsenal.remove(bullet)

    def draw(self):
        """Render all active lasers."""
        for bullet in self.arsenal:
            bullet.draw_bullet()

    def fire_bullet(self):
        """Create a projectile and return True if a slot is available."""
        if len(self.arsenal) >= self.settings.bullets_allowed:
            return False
        self.arsenal.add(Bullet(self.game))
        return True
