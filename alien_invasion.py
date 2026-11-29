"""
Program Name: Neon Space Shooter - Track 2
Author: Colin Lee
Purpose: Run the game, manage player controls, custom alien
fleets, bullet collisions, and audiovisual explosion effects.
Starter Code Links: https://github.com/clee0106/alien_Invasion_starter/pull/4
Project Repository: https://github.com/clee0106/alien_Invasion_starter/tree/track_2_assets
Date Updated: November 29, 2026
"""
import sys
import pygame
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from time import sleep
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard
from pathlib import Path
from explosion import Explosion

class AlienInvasion:
    """Overall class to manage game assets and behavior"""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
    (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Neon Space Shooter - Track 2")

        background_path = Path(__file__).resolve().parent / "Assets" / "images" / "Starbasesnow.png"
        self.background = pygame.image.load(str(background_path)).convert()
        self.background = pygame.transform.scale(
            self.background,
            (self.settings.screen_width, self.settings.screen_height)
        )

        laser_sound_path = Path(__file__).resolve().parent / "Assets" / "sound" / "laser.mp3"
        self.laser_sound = pygame.mixer.Sound(str(laser_sound_path))
        self.laser_sound.set_volume(0.3)
        # Load the custom explosion sound.
        explosion_sound_path = Path(__file__).resolve().parent / "Assets" / "sound" / "explosion.mp3"
        self.explosion_sound = pygame.mixer.Sound(str(explosion_sound_path))
        self.explosion_sound.set_volume(0.3)

        # Milestone 1: Disable tutorial scoring and enemy features.
        # These will be restored in later milestones.
        # self.stats = GameStats(self)
        # self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()

        # Initialize the custom alien fleet.
        self.aliens = pygame.sprite.Group()
        self._create_fleet()
        
        # Store active explosion animations.
        self.explosions = pygame.sprite.Group()

        # Milestone 1 runs immediately without a Play button.
        self.game_active = True

        # self.play_button = Button(self, "Play")

    def run_game(self):
        """Run the main game loop with player and alien movement."""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                self.explosions.update()

            self._update_screen()
            self.clock.tick(60)

    def _update_bullets(self):
        """Update bullet positions and remove old bullets."""
        self.bullets.update()

        for bullet in self.bullets.copy():
                if bullet.rect.bottom <= 0:
                    self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        """Remove hit aliens and create explosion animations."""
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )

        if collisions:
            for aliens in collisions.values():
                for alien in aliens:
                    explosion = Explosion(
                        (alien.rect.centerx, alien.rect.bottom)
                    )
                    self.explosions.add(explosion)
                    self.explosion_sound.play()

        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
        
    def _update_aliens(self):
        """Check fleet edges and update alien positions."""
        self._check_fleet_edges()
        self.aliens.update()

    def _ship_hit(self):
        """Respond to the ship being hit by an alien."""
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.sb.prep_ships()

            self.bullets.empty()
            self.aliens.empty()

            self._create_fleet()
            self.ship.center_ship()

            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def _check_aliens_bottom(self):
        """Check if any aliens have reached the bottom of the screen."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break    

    def _check_aliens_bottom(self):
        """Check if any aliens have reached the bottom of the screen."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break
    
    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            # Milestone 1: Play button disabled.
            # elif event.type == pygame.MOUSEBUTTONDOWN:
            #     mouse_pos = pygame.mouse.get_pos()
            #     self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        """Start a new game when the player clicks Play."""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)

        if button_clicked and not self.game_active:
            self.settings.initialize_dynamic_settings()
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            self.game_active = True

            self.bullets.empty()
            self.aliens.empty()

            self._create_fleet()
            self.ship.center_ship()

            pygame.mouse.set_visible(False)

    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_bullet(self):
        """Create a new bullet and play the laser sound."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self.laser_sound.play()

    def _create_fleet(self):
        """Create a custom V-shaped fleet of aliens."""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        center_x = self.settings.screen_width // 2
        spacing_x = alien_width * 1.5
        spacing_y = alien_height

        for position in range(-4, 5):
            x = center_x + position * spacing_x
            x -= alien_width // 2
            y = alien_height + (4 - abs(position)) * spacing_y

            self._create_alien(int(x), int(y))

    def _create_alien(self, x_position, y_position):
        """Create an alien and place it in the row."""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        """Respond if any aliens have reached an edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drop the fleet and change its direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed

        self.settings.fleet_direction *= -1

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.blit(self.background, (0, 0))

        for bullet in self.bullets.sprites():
            bullet.draw_bullet()

        self.ship.blitme()
        # Draw the custom alien fleet.
        self.aliens.draw(self.screen)
        self.explosions.draw(self.screen)
        # if not self.game_active:
        #     self.play_button.draw_button()
       
        pygame.display.flip()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
