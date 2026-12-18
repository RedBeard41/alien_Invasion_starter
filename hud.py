"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Display live score, high score, level, and custom ship life icons.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
import pygame

from button import CYAN, INK, MAGENTA, MUTED, PANEL, VIOLET, WHITE, ui_font


class HUD:
    """Render four evenly spaced readouts above the playfield."""

    def __init__(self, game):
        """Build cached display panels and scale the player ship once for lives."""
        self.screen = game.screen
        self.stats = game.stats
        self.settings = game.settings
        self.value_font = ui_font(33, bold=True)
        self.ship_icon = pygame.transform.smoothscale(game.ship.image, (34, 34))
        self.empty_icon = self.ship_icon.copy()
        self.empty_icon.set_alpha(52)

        width = self.screen.get_width()
        height = self.settings.hud_height
        self.backplate = pygame.Surface((width, height))
        self.backplate.fill(INK)
        pygame.draw.line(self.backplate, (39, 62, 98), (0, height - 1), (width, height - 1))
        gap = 12
        panel_width = (width - gap * 5) // 4
        self.cards = []
        label_font = ui_font(14, bold=True)
        labels = ("SCORE", "HIGH SCORE", "LEVEL", "LIVES")
        for index, (label, accent) in enumerate(zip(labels, (CYAN, VIOLET, CYAN, MAGENTA))):
            card = pygame.Rect(gap + index * (panel_width + gap), 10, panel_width, height - 22)
            self.cards.append(card)
            pygame.draw.rect(self.backplate, PANEL, card, border_radius=8)
            pygame.draw.rect(self.backplate, (52, 72, 109), card, width=1, border_radius=8)
            pygame.draw.line(self.backplate, accent,
                             (card.left + 12, card.top), (card.left + 54, card.top), 2)
            self.backplate.blit(label_font.render(label, True, MUTED),
                                (card.left + 15, card.top + 12))

    def draw(self):
        """Paint the dashboard from the current GameStats values."""
        self.screen.blit(self.backplate, (0, 0))
        values = (f"{self.stats.score:,}", f"{self.stats.high_score:,}", f"{self.stats.level:02}")
        for card, value in zip(self.cards, values):
            self.screen.blit(self.value_font.render(value, True, WHITE),
                             (card.left + 15, card.top + 34))

        lives_card = self.cards[3]
        for index in range(self.stats.ship_limit):
            icon = self.ship_icon if index < self.stats.lives_remaining else self.empty_icon
            self.screen.blit(icon, (lives_card.left + 15 + index * 42, lives_card.top + 34))
