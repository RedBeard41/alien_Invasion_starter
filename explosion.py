"""Program Name: Neon Defender Explosion
Author: Xavier Chitison
Purpose: Render a short, expanding neon burst at each alien hit.
Starter Code Links: https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-11-29
"""
import pygame


class Explosion:
    """Draw a cyan shockwave and purple sparks at a fixed impact position."""

    duration_ms = 340
    extent = 56
    spark_directions = tuple(pygame.Vector2(1, 0).rotate(angle) for angle in range(0, 360, 45))

    def __init__(self, center):
        """Record the impact center and start time in milliseconds."""
        self.center = center
        self.started_at = pygame.time.get_ticks()

    def expired(self, now):
        """Return whether the burst has reached the end of its fade."""
        return now - self.started_at >= self.duration_ms

    def draw(self, screen, now):
        """Expand and fade the burst according to elapsed time."""
        progress = (now - self.started_at) / self.duration_ms
        alpha = round(255 * (1 - progress))
        radius = round(9 + 31 * progress)
        layer = pygame.Surface((2 * self.extent, 2 * self.extent), pygame.SRCALPHA)
        origin = (self.extent, self.extent)
        pygame.draw.circle(layer, (162, 65, 255, alpha // 4), origin, radius)
        pygame.draw.circle(layer, (60, 245, 255, alpha), origin, radius, 2)
        pygame.draw.circle(layer, (201, 100, 255, alpha), origin, radius // 2, 2)
        for direction in self.spark_directions:
            start = direction * (radius + 3) + origin
            end = direction * (radius + 11) + origin
            pygame.draw.line(layer, (201, 100, 255, alpha), start, end, 2)
        screen.blit(layer, layer.get_rect(center=self.center))
