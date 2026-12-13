import sys
import pygame
from settings import Settings
from ship import Ship
from arsenal import Arsenal
from fleet import AlienFleet
from game_stats import GameStats

class AlienInvasion:

    """Run and manage the Alien Invasion game."""

    def __init__(self) -> None:
        """Initialize the game, settings, and game assets."""
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()
        
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
            )
        pygame.display.set_caption(self.settings.name)


        self.bg_image = pygame.image.load(self.settings.bg_file)
        self.bg_image = pygame.transform.scale(
            self.bg_image, (self.settings.screen_width, self.settings.screen_height)
            )

        

        self.running = True

        self.running = True

        self.bg_image = pygame.image.load(self.settings.bg_file)
        self.bg_image = pygame.transform.scale(
            self.bg_image, (self.settings.screen_width, self.settings.screen_height)
            )    

        
        self.game_stats = GameStats(self)
        self.game_stats.game_over = False
        self.running = True
        self.clock = pygame.time.Clock()

        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.7)

        self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)
        self.impact_sound.set_volume(0.7)
        

        self.ship = Ship(self, Arsenal(self))
        self.fleet = AlienFleet(self)
        # self.game_stats = GameStats(self)  # Already initialized above, no need to reinitialize here
    

    def run_game(self) -> None:
    
        while self.running:
            self._check_events()

            if not self.game_stats.game_over:
                self.ship.update()
                self.fleet.update_fleet()
                self.check_collisions()

            self._update_screen()
            self.clock.tick(self.settings.fps)

    def check_collisions(self):
        if self.ship.check_collision(self.fleet.fleet):
            self.impact_sound.play()
            self.check_game_status()
            return



        if self.fleet.check_bottom():
            self.impact_sound.play()
            self.check_game_status()
            return

        collisions = self.fleet.check_collisions(self.ship.arsenal.arsenal)
        if collisions:
            self.impact_sound.play()
            self.impact_sound.fadeout(500)
            self.game_stats.update(collisions)

                

        if self.fleet.check_destroyed():
            self.reset_level()
            self.settings.increase_difficulty()
            self.game_stats.update_level()
                
         
          


    def check_game_status(self):
    
        self.game_stats.ships_left -= 1

        if self.game_stats.ships_left > 0:
            self.reset_level()
            self.ship.center_ship()
        else:
            self.game_stats.game_over = True
            print("Game Over!")






    def reset_level(self):
        self.ship.arsenal.arsenal.empty()
        self.fleet.fleet.empty()
        self.fleet.create_fleet()

    def restart_game(self):
        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()
        self.reset_level()
        self.ship.center_ship()
        self.game_stats.game_over = False
        
        pygame.mouse.set_visible(False)
        

    

    def _update_screen(self):
        self.screen.blit(self.bg_image, (0, 0))
        self.ship.draw()
        self.fleet.draw()
        pygame.display.flip()

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            

    def _check_button_clicked(self):
        mouse_pos = pygame.mouse.get_pos()
        if self.play_button.check_clicked(mouse_pos):
            self.restart_game()

    def _check_keydown_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            if self.ship.fire_bullet():
                self.laser_sound.play()
        elif event.key == pygame.K_q:
            self.running = False
            pygame.quit()
            sys.exit()
        
    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
