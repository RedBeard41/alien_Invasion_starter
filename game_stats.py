"""
Program Name: Neon Space Shooter - Track 2
Author: Colin Lee
Purpose: Manage player lives, score, high score, and level progression.
Starter Code Links: https://github.com/clee0106/alien_Invasion_starter/pull/4
Date Updated: November 29, 2026
"""

class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.reset_stats()
        self.high_score = 0

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1