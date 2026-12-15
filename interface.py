"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Present the animated main menu and game-over interface.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
import math
import random

import pygame

from button import Button, CYAN, MAGENTA, MUTED, PANEL, VIOLET, WHITE, ui_font
from game_stats import GameState


class Interface:
    """Render the two inactive screens and expose their clickable actions."""

    def __init__(self, game):
        """Prepare reusable artwork, fonts, and buttons for the game's screen."""
        self.screen = game.screen
        self.stats = game.stats
        self.kicker_font = ui_font(15, bold=True)
        self.body_font = ui_font(20)
        self.hint_font = ui_font(16)
        self.score_font = ui_font(34, bold=True)
        self.headline_font = ui_font(94, bold=True)
        self.game_over_font = ui_font(66, bold=True)
        self.hero_ship = pygame.transform.smoothscale(game.ship.image, (288, 288))

        self.buttons = {
            GameState.WAITING: {
                "play": Button(game, "Play", (64, 462, 282, 60), primary=True),
                "quit": Button(game, "Exit", (360, 462, 126, 60)),
            },
            GameState.GAME_OVER: {
                "play": Button(game, "Play Again", (276, 486, 206, 54), primary=True),
                "menu": Button(game, "Main Menu", (496, 486, 206, 54)),
                "quit": Button(game, "Quit", (716, 486, 206, 54)),
            },
        }

        rng = random.Random(2026)
        self.stars = tuple(
            (rng.randrange(620, 1134), rng.randrange(445), rng.uniform(4, 19),
             rng.uniform(0, math.tau), rng.choice((1, 1, 2)))
            for _ in range(72)
        )
        self.hero_glow = self._build_hero_glow()
        self.menu_backplate = self._build_menu_backplate()
        self.game_over_backplate = self._build_game_over_backplate()

    @staticmethod
    def _draw_text(target, font, label, color, position, *, centered=False):
        """Blit text to a surface using its top-left or center as the anchor."""
        text = font.render(label, True, color)
        rect = text.get_rect(center=position) if centered else text.get_rect(topleft=position)
        target.blit(text, rect)

    @staticmethod
    def _build_hero_glow():
        """Return the cached orbital art around the main menu's custom ship."""
        hero = pygame.Surface((540, 462), pygame.SRCALPHA)
        center = (270, 231)
        # Translucent rings keep the original starfield visible through the artwork.
        for radius in range(228, 4, -2):
            strength = (1 - radius / 230) ** 1.8
            pygame.draw.circle(hero, (55, 49, 134, round(160 * strength)), center, radius)

        for radius in (121, 167, 206):
            pygame.draw.circle(hero, (118, 135, 235, 66), center, radius, 1)
        outer = pygame.Rect(0, 0, 412, 412)
        outer.center = center
        for start, stop, accent in (
            (0.16, 0.77, CYAN), (1.36, 2.03, VIOLET),
            (2.72, 3.21, CYAN), (4.2, 4.83, VIOLET), (5.25, 5.69, CYAN),
        ):
            pygame.draw.arc(hero, (*accent, 170), outer, start, stop, 2)
        for tick in range(48):
            angle = tick * math.tau / 48
            direction = pygame.Vector2(math.cos(angle), math.sin(angle))
            length = 12 if tick % 6 == 0 else 5
            start = direction * (180 - length) + center
            end = direction * 180 + center
            pygame.draw.line(hero, (137, 174, 232, 110), start, end)

        pygame.draw.line(hero, (109, 149, 222, 75), (20, 231), (520, 231))
        pygame.draw.line(hero, (109, 149, 222, 75), (270, 14), (270, 448))
        for x, y, color in ((83, 110, VIOLET), (472, 161, CYAN), (432, 365, MAGENTA)):
            pygame.draw.circle(hero, (*color, 165), (x, y), 9, 1)
            pygame.draw.circle(hero, color, (x, y), 3)
        return hero

    def _build_menu_backplate(self):
        """Return a cached layer for the front screen's framing and fixed text."""
        layer = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        layer.fill((4, 7, 21, 154))
        border = pygame.Rect(31, 31, 1138, 738)
        pygame.draw.rect(layer, (46, 70, 121), border, width=1, border_radius=12)
        pygame.draw.line(layer, CYAN, (64, 63), (116, 63), 2)
        self._draw_text(layer, self.kicker_font, "OUTPOST DEFENSE", CYAN, (64, 78))
        # The two bright title lines leave room for the full-size ship beside them.
        self._draw_text(layer, self.headline_font, "NEON", WHITE, (56, 114))
        self._draw_text(layer, self.headline_font, "DEFENDER", CYAN, (56, 209))
        self._draw_text(layer, self.body_font, "Intercept the invading fleet.", WHITE, (64, 350))
        self._draw_text(layer, self.body_font, "Clear each wave before it reaches the outpost.",
                        MUTED, (64, 383))

        record = pygame.Rect(923, 57, 212, 78)
        pygame.draw.rect(layer, PANEL, record, border_radius=8)
        pygame.draw.rect(layer, (64, 78, 124), record, width=1, border_radius=8)
        self._draw_text(layer, self.kicker_font, "HIGH SCORE", VIOLET, (940, 68))

        self._draw_text(layer, self.kicker_font, "FLIGHT CONTROLS", CYAN, (64, 626))
        for index, (label, keys) in enumerate((
            ("MOVE", "A / D or Left / Right"), ("FIRE", "Space"),
            ("START", "Enter"), ("QUIT", "Q or Esc"),
        )):
            rect = pygame.Rect(64 + index * 271, 652, 258, 77)
            pygame.draw.rect(layer, PANEL, rect, border_radius=8)
            pygame.draw.rect(layer, (52, 72, 109), rect, width=1, border_radius=8)
            self._draw_text(layer, self.kicker_font, label, MUTED, (rect.left + 15, rect.top + 13))
            self._draw_text(layer, self.body_font, keys, WHITE, (rect.left + 15, rect.top + 38))
        return layer

    def _build_game_over_backplate(self):
        """Return a cached modal frame, headings, and keyboard help."""
        layer = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        layer.fill((4, 7, 20, 186))
        panel = pygame.Rect(246, 171, 708, 452)
        pygame.draw.rect(layer, (109, 64, 149, 85), panel.inflate(16, 16), border_radius=19)
        pygame.draw.rect(layer, (14, 19, 40), panel, border_radius=14)
        pygame.draw.rect(layer, (137, 93, 177), panel, width=1, border_radius=14)
        pygame.draw.line(layer, MAGENTA, (540, panel.top), (660, panel.top), 2)
        self._draw_text(layer, self.game_over_font, "GAME OVER", WHITE, (600, 249), centered=True)
        for index, (label, accent) in enumerate((
            ("FINAL SCORE", CYAN), ("HIGH SCORE", VIOLET), ("LEVEL REACHED", MAGENTA),
        )):
            card = pygame.Rect(276 + index * 220, 337, 206, 98)
            pygame.draw.rect(layer, PANEL, card, border_radius=8)
            pygame.draw.rect(layer, (60, 72, 116), card, width=1, border_radius=8)
            self._draw_text(layer, self.kicker_font, label, accent, (card.centerx, 358),
                            centered=True)
        self._draw_text(layer, self.hint_font, "Enter / R  Replay     ·     M  Menu     ·     Q / Esc  Quit",
                        MUTED, (600, 575), centered=True)
        return layer

    def _draw_hero(self, seconds):
        """Animate menu stars and float the original ship artwork in its frame."""
        self.screen.blit(self.hero_glow, (594, 134))
        for x, y, speed, phase, radius in self.stars:
            drift = 145 + (y + seconds * speed) % 454
            brightness = round(95 + 44 * math.sin(seconds * 2 + phase))
            pygame.draw.circle(self.screen, (brightness, brightness + 22, brightness + 53),
                               (x, drift), radius)
        bob = round(9 * math.sin(seconds * 1.6))
        self.screen.blit(self.hero_ship, self.hero_ship.get_rect(center=(864, 365 + bob)))

    def _draw_buttons(self, state):
        """Draw only the supplied state's controls with current pointer feedback."""
        position = pygame.mouse.get_pos()
        for button in self.buttons[state].values():
            button.draw_button(position)

    def draw_menu(self):
        """Draw the starfield treatment, ship artwork, controls, and record."""
        self.screen.blit(self.menu_backplate, (0, 0))
        self._draw_hero(pygame.time.get_ticks() / 1000)
        self._draw_text(self.screen, self.score_font, f"{self.stats.high_score:,}", WHITE, (939, 88))
        self._draw_buttons(GameState.WAITING)

    def draw_game_over(self):
        """Overlay the ended run's readouts and relevant controls."""
        self.screen.blit(self.game_over_backplate, (0, 0))
        if self.stats.new_high_score:
            self._draw_text(self.screen, self.kicker_font, "NEW HIGH SCORE", CYAN, (600, 304),
                            centered=True)
        values = (f"{self.stats.score:,}", f"{self.stats.high_score:,}", str(self.stats.level))
        for index, value in enumerate(values):
            self._draw_text(self.screen, self.score_font, value, WHITE, (379 + index * 220, 399),
                            centered=True)
        self._draw_buttons(GameState.GAME_OVER)

    def action_at(self, state, position):
        """Return the clicked action name, or None for an inactive screen area."""
        for action, button in self.buttons.get(state, {}).items():
            if button.is_clicked(position):
                return action
        return None
