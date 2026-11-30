"""Program Name: Neon Defender Alien
Author: Xavier Chitison
Purpose: Move and animate an original neon alien.
Starter Code Links: https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-11-29
"""
import pygame


class Alien(pygame.sprite.Sprite):
    """Represent an alien that shares the fleet's animation and direction."""

    def __init__(self, fleet, x, y):
        """Position the alien at the supplied top-left coordinates."""
        super().__init__()
        self.fleet = fleet
        self.image = fleet.frames[0]
        self.rect = self.image.get_rect(topleft=(x, y))
        self.x = float(x)

    def update(self):
        """Move sideways and display the current fleet animation frame."""
        self.x += self.fleet.settings.fleet_speed * self.fleet.fleet_direction
        self.rect.x = round(self.x)
        self.image = self.fleet.frames[self.fleet.frame_index]

    def check_edges(self):
        """Check whether the next step would reach the edge we are heading toward."""
        step = self.fleet.settings.fleet_speed * self.fleet.fleet_direction
        next_left = self.x + step
        if step > 0:
            return next_left + self.rect.width >= self.fleet.screen.get_width()
        return next_left <= 0
