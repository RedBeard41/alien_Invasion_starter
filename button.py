"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Draw and hit-test the game's interactive menu buttons.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
import pygame


INK = (5, 12, 27)
PANEL = (12, 23, 44)
CYAN = (117, 255, 238)
VIOLET = (172, 141, 255)
MAGENTA = (255, 125, 207)
WHITE = (237, 248, 255)
MUTED = (157, 181, 208)


def ui_font(size, *, bold=False):
    """Load a web-safe system font of the requested pixel size and weight.

    Use Pygame's bundled default font when the system has none of the
    preferred families. Returns a ready-to-render Font.
    """
    for family in ("Trebuchet MS", "Verdana", "Arial"):
        if pygame.font.match_font(family, bold=bold):
            return pygame.font.SysFont(family, size, bold=bold)
    font = pygame.font.Font(None, size)
    font.set_bold(bold)
    return font


class Button:
    """Draw an interactive label and expose its rectangular mouse target."""

    def __init__(self, game, msg, rect, *, primary=False):
        """Cache label artwork for the given screen, caption, and hitbox."""
        self.screen = game.screen
        self.rect = pygame.Rect(rect)
        self.primary = primary
        self.hover_progress = 0.0
        self.last_draw_at = pygame.time.get_ticks()
        text_color = INK if primary else WHITE
        self.msg_image = ui_font(23, bold=True).render(msg, True, text_color)

    def draw_button(self, position=None):
        """Draw the label and animate its fill as the pointer enters or leaves."""
        if position is None:
            position = pygame.mouse.get_pos()
        now = pygame.time.get_ticks()
        step = min((now - self.last_draw_at) / 140, 1)
        self.last_draw_at = now
        if self.is_clicked(position):
            self.hover_progress = min(self.hover_progress + step, 1)
        else:
            self.hover_progress = max(self.hover_progress - step, 0)

        if self.primary:
            fill = pygame.Color(*CYAN).lerp(pygame.Color(208, 255, 249), self.hover_progress)
            border = (194, 255, 247)
        else:
            fill = pygame.Color(*PANEL).lerp(pygame.Color(40, 55, 88), self.hover_progress)
            border = pygame.Color(66, 86, 125).lerp(pygame.Color(*CYAN), self.hover_progress)
        pygame.draw.rect(self.screen, fill, self.rect, border_radius=8)
        pygame.draw.rect(self.screen, border, self.rect, width=1, border_radius=8)
        self.screen.blit(self.msg_image, self.msg_image.get_rect(center=self.rect.center))

    def is_clicked(self, position):
        """Return whether the supplied screen coordinates fall in the hitbox."""
        return self.rect.collidepoint(position)
