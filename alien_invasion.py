"""Program Name: Neon Defender - Alien Invasion (Track 2, Milestone 2)
Author: Xavier Chitison
Purpose: Run the neon fleet demo with arcade collisions and custom audio.
Starter Code Links: https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-11-29
"""
import pygame
from Settings import Settings
from asset_generator import generate_assets
from ship import Ship
from arsenal import ShipArsenal
from alien_fleet import AlienFleet
from explosion import Explosion


class AlienInvasion:
    """Run Milestone 2 with an animated alien fleet."""

    def __init__(self):
        """Initialize graphics, sprites, and optional sound."""
        generate_assets()
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption(self.settings.name)
        self.bg = pygame.image.load(str(self.settings.bg_file)).convert()
        self.bg = pygame.transform.scale(self.bg, self.screen.get_size())
        self.clock = pygame.time.Clock()
        self.running = True
        self.arsenal = ShipArsenal(self)
        self.ship = Ship(self, self.arsenal)
        self.fleet = AlienFleet(self)
        self.explosions = []
        self.lives_remaining = self.settings.ship_lives
        self.laser_sound = None
        self.explosion_sound = None
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            self.laser_sound = pygame.mixer.Sound(str(self.settings.laser_sound))
            self.laser_sound.set_volume(0.4)
            self.explosion_sound = pygame.mixer.Sound(str(self.settings.explosion_sound))
            self.explosion_sound.set_volume(0.55)
            pygame.mixer.set_num_channels(32)
        except pygame.error:
            print("Audio unavailable; visual demo will continue.")

    def run_game(self):
        """Advance the ship, lasers, and fleet until the player exits."""
        while self.running:
            self._check_events()
            if self.running and self.lives_remaining:
                self.ship.update()
                self.arsenal.update_arsenal()
                self.fleet.update_fleet()
                self._check_collisions()
            self._updated_screen()
            self.clock.tick(self.settings.FPS)
        pygame.quit()

    def _start_game(self):
        """Restore three lives, initial speeds, and the opening wedge."""
        self.lives_remaining = self.settings.ship_lives
        self.settings.initialize_dynamic_settings()
        self._reset_wave()

    def _reset_wave(self):
        """Clear lasers, rebuild the fleet, and center the ship after a loss."""
        self.arsenal.arsenal.empty()
        self.fleet.create_fleet()
        self.ship._center_ship()
        self.ship.moving_left = False
        self.ship.moving_right = False

    def _check_collisions(self):
        """Trigger hit effects, handle lost lives, and advance cleared waves."""
        destroyed = self.fleet.check_collisions(self.arsenal.arsenal)
        for center in destroyed:
            self.explosions.append(Explosion(center))
            if self.explosion_sound:
                self.explosion_sound.play()

        if self.ship.check_collisions(self.fleet.aliens) or self.fleet.reached_bottom():
            self.lives_remaining -= 1
            if self.lives_remaining:
                self._reset_wave()
            else:
                self.arsenal.arsenal.empty()
                self.ship.moving_left = False
                self.ship.moving_right = False
        elif not self.fleet.aliens:
            self.settings.increase_difficulty()
            self.arsenal.arsenal.empty()
            self.fleet.create_fleet()

    def _updated_screen(self):
        """Draw the scene with explosions behind the active alien sprites."""
        self.screen.blit(self.bg, (0, 0))
        self.ship.draw()
        now = pygame.time.get_ticks()
        self.explosions = [burst for burst in self.explosions if not burst.expired(now)]
        for burst in self.explosions:
            burst.draw(self.screen, now)
        self.fleet.draw()
        self.arsenal.draw()
        pygame.display.flip()

    def _check_events(self):
        """Process movement, shooting, and quitting."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_keydown_events(self, event):
        """Handle movement, firing, quitting, and restarting after a loss."""
        if event.key in (pygame.K_q, pygame.K_ESCAPE):
            self.running = False
            return
        if not self.lives_remaining:
            if event.key == pygame.K_r:
                self._start_game()
            return
        if event.key in (pygame.K_RIGHT, pygame.K_d):
            self.ship.moving_right = True
        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            if self.ship.fire() and self.laser_sound:
                self.laser_sound.play()

    def _check_keyup_events(self, event):
        """Stop ship movement when a directional key is released."""
        if event.key in (pygame.K_RIGHT, pygame.K_d):
            self.ship.moving_right = False
        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self.ship.moving_left = False


if __name__ == "__main__":
    AlienInvasion().run_game()
