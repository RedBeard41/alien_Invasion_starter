"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Run the arcade game and coordinate its states, sprites, interface, and audio.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
import pygame

from Settings import Settings
from alien_fleet import AlienFleet
from arsenal import ShipArsenal
from audio import GameAudio
from explosion import Explosion
from game_stats import GameState, GameStats
from hud import HUD
from interface import Interface
from ship import Ship


LEFT_KEYS = {pygame.K_LEFT, pygame.K_a}
RIGHT_KEYS = {pygame.K_RIGHT, pygame.K_d}
MOVEMENT_KEYS = LEFT_KEYS | RIGHT_KEYS


class AlienInvasion:
    """Manage the game window and connect input, gameplay, rendering, and sound."""

    def __init__(self, high_score_file=None):
        """Open the main menu and load the assets and optional test score file."""
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption(self.settings.name)
        self.bg = pygame.image.load(str(self.settings.bg_file)).convert()
        if self.bg.get_size() != self.screen.get_size():
            self.bg = pygame.transform.smoothscale(self.bg, self.screen.get_size())

        self.clock = pygame.time.Clock()
        self.running = True
        self.arena = self.screen.get_rect()
        self.arena.top = self.settings.hud_height
        self.arena.height -= self.settings.hud_height
        self.stats = GameStats(self.settings.ship_lives, high_score_file)
        self.arsenal = ShipArsenal(self)
        self.ship = Ship(self, self.arsenal)
        self.fleet = AlienFleet(self)
        self.explosions = []
        self.movement_keys = set()
        self.hud = HUD(self)
        self.interface = Interface(self)
        self.audio = GameAudio(self.settings)

    def run_game(self):
        """Handle input, update active gameplay, and draw at up to 60 FPS until exit."""
        try:
            while self.running:
                self._check_events()
                if self.running:
                    self._update_gameplay()
                    self._updated_screen()
                    self.clock.tick(self.settings.FPS)
        finally:
            self.audio.stop()
            pygame.quit()

    def _start_game(self):
        """Restore the starting counters and sprites, then switch to gameplay music."""
        self.settings.initialize_dynamic_settings()
        self.stats.reset_stats()
        self.explosions.clear()
        self._reset_wave()
        self.audio.play_gameplay_music()

    def _reset_wave(self):
        """Clear lasers and movement, recenter the ship, and rebuild the current wedge."""
        self.arsenal.arsenal.empty()
        self.fleet.create_fleet()
        self.ship._center_ship()
        self._stop_movement()

    def _stop_movement(self):
        """Clear pressed direction keys and both ship movement flags."""
        self.movement_keys.clear()
        self._sync_movement()

    def _sync_movement(self):
        """Set ship flags from all held keys so movement aliases work together."""
        self.ship.moving_left = bool(self.movement_keys & LEFT_KEYS)
        self.ship.moving_right = bool(self.movement_keys & RIGHT_KEYS)

    def _update_gameplay(self):
        """Advance sprites and resolve collisions only when the player is in a run."""
        if self.stats.game_active:
            self.ship.update()
            self.arsenal.update_arsenal()
            self.fleet.update_fleet()
            self._check_collisions()

    def _check_collisions(self):
        """Score destroyed aliens, apply one life loss, or advance a cleared wave."""
        destroyed = self.fleet.check_collisions(self.arsenal.arsenal)
        if destroyed:
            # The fleet returns one center per removed enemy, even for overlapping hits.
            self.stats.add_score(len(destroyed) * self.settings.alien_points)
            for center in destroyed:
                self.explosions.append(Explosion(center))
                self.audio.play_explosion()

        if self.ship.check_collisions(self.fleet.aliens) or self.fleet.reached_bottom():
            self.stats.lose_life()
            if self.stats.game_active:
                self._reset_wave()
            else:
                self.arsenal.arsenal.empty()
                self._stop_movement()
                self.audio.play_game_over_music()
        elif not self.fleet.aliens:
            self.stats.advance_level()
            self.settings.increase_difficulty()
            self.arsenal.arsenal.empty()
            self.fleet.create_fleet()

    def _updated_screen(self):
        """Draw the menu or the playfield and HUD, with any final-score overlay."""
        self.screen.blit(self.bg, (0, 0))
        if self.stats.waiting_to_start:
            self.interface.draw_menu()
        else:
            self.screen.set_clip(self.arena)
            self.ship.draw()
            now = pygame.time.get_ticks()
            self.explosions[:] = [burst for burst in self.explosions if not burst.expired(now)]
            # Drawing explosions first keeps surviving invaders visible above them.
            for burst in self.explosions:
                burst.draw(self.screen, now)
            self.fleet.draw()
            self.arsenal.draw()
            self.screen.set_clip(None)
            self.hud.draw()
            if self.stats.state == GameState.GAME_OVER:
                self.interface.draw_game_over()
        pygame.display.flip()

    def _perform_action(self, action):
        """Play feedback for a selected action and apply its state transition."""
        click = self.audio.play_click()
        if action == "play":
            self._start_game()
        elif action == "menu":
            # Leave the endgame track running until Play or Exit.
            self.stats.state = GameState.WAITING
        elif action == "quit":
            if click is not None:
                # Give the short exit effect time to reach the device before SDL closes.
                pygame.time.wait(120)
            self.running = False

    def _check_events(self):
        """Read window, keyboard, and single-click events from Pygame's queue."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.WINDOWFOCUSLOST:
                self._stop_movement()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                action = self.interface.action_at(self.stats.state, event.pos)
                if action is not None:
                    self._perform_action(action)
            if not self.running:
                break

    def _check_keydown_events(self, event):
        """Apply a pressed key to global exit, menu actions, or active gameplay."""
        key = event.key
        if key in (pygame.K_q, pygame.K_ESCAPE):
            self.running = False
        elif self.stats.game_active:
            if key in MOVEMENT_KEYS:
                self.movement_keys.add(key)
                self._sync_movement()
            elif key == pygame.K_SPACE and self.ship.fire():
                self.audio.play_laser()
        elif key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            self._perform_action("play")
        elif self.stats.state == GameState.GAME_OVER:
            if key == pygame.K_r:
                self._perform_action("play")
            elif key == pygame.K_m:
                self._perform_action("menu")

    def _check_keyup_events(self, event):
        """Release a direction key while preserving any other held direction keys."""
        if event.key in MOVEMENT_KEYS:
            self.movement_keys.discard(event.key)
            self._sync_movement()


if __name__ == "__main__":
    AlienInvasion().run_game()
