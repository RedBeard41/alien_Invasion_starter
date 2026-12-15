"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Build and move the animated wedge formation and resolve laser hits.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
import pygame

from alien import Alien


class AlienFleet:
    """Manage the wedge and its shared movement and animation."""

    def __init__(self, game):
        """Load the shared frames and playfield from the game and populate its wedge."""
        self.settings = game.settings
        self.screen = game.screen
        self.arena = game.arena
        size = (self.settings.alien_width, self.settings.alien_height)
        self.frames = tuple(
            pygame.transform.smoothscale(pygame.image.load(str(path)).convert_alpha(), size)
            for path in self.settings.alien_frames
        )
        self.aliens = pygame.sprite.Group()
        self.create_fleet()

    def create_fleet(self):
        """Rebuild a centered wedge with its point facing the player."""
        self.aliens.empty()
        self.fleet_direction = self.settings.fleet_direction
        self.frame_index = 0
        self.animation_ticks = 0
        width, height = self.frames[0].get_size()
        center = self.arena.centerx
        spacing = width + 18
        for row, count in enumerate((9, 7, 5, 3, 1)):
            # Each row loses one alien per side and stays centered on the same axis.
            left = center - (width + (count - 1) * spacing) // 2
            y = self.arena.top + 36 + row * (height + 12)
            for column in range(count):
                self.aliens.add(Alien(self, left + column * spacing, y))

    def update_fleet(self):
        """Drop and reverse at an edge, then advance all aliens together."""
        if any(alien.check_edges() for alien in self.aliens):
            self.fleet_direction *= -1
            for alien in self.aliens:
                alien.rect.y += self.settings.fleet_drop_speed
        self.animation_ticks += 1
        # At 60 updates per second, holding each pose for 12 ticks gives a 5 Hz switch.
        if self.animation_ticks == self.settings.alien_frame_ticks:
            self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.animation_ticks = 0
        self.aliens.update()

    def draw(self):
        """Blit all surviving alien sprites."""
        self.aliens.draw(self.screen)

    def check_collisions(self, projectiles):
        """Remove aliens and projectiles that overlap, returning each destroyed alien's center."""
        hits = pygame.sprite.groupcollide(self.aliens, projectiles, False, True)
        # Save the centers before removing the sprites so effects can outlive the wave.
        centers = [alien.rect.center for alien in hits]
        for alien in hits:
            alien.kill()
        return centers

    def reached_bottom(self):
        """Return whether any alien has breached the lower edge of the playfield."""
        return any(alien.rect.bottom >= self.arena.bottom for alien in self.aliens)
