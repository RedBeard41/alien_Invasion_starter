
import pygame
from typing import TYPE_CHECKING
from alien import Alien

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
class AlienFleet:
    def __init__(self, game: "AlienInvasion") -> None:
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()
        self.fleet_direction = self.settings.fleet_direction
        self.fleet_drop_speed = self.settings.fleet_drop_speed

        self.create_fleet()

    def create_fleet(self) -> None:
        alien_w = self.settings.alien_w
        alien_h = self.settings.alien_h
        screen_w = self.settings.screen_width
        screen_h = self.settings.screen_height

        fleet_w, fleet_h = self.calc_fleet_size(
            alien_w, screen_w, alien_h, screen_h
        )

        x_offset, y_offset = self.calc_offsets(
            alien_w, alien_h, screen_w, fleet_w, fleet_h
        )

        self.create_rec_fleet(
            alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset
        )

    def create_rec_fleet(self, alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset):
        for row in range(fleet_h):
            for col in range(fleet_w):
                current_x = alien_w * col + x_offset
                current_y = alien_h * row + y_offset
                self._create_alien(current_x, current_y)

    def calc_offsets(self, alien_w, alien_h, screen_w, fleet_w, fleet_h):
        half_screen_h = self.settings.screen_height // 2
        fleet_horizontal_space = fleet_w * alien_w
        fleet_vertical_space = fleet_h * alien_h

        x_offset = int((screen_w - fleet_horizontal_space) // 2)
        y_offset = int((half_screen_h - fleet_vertical_space) // 2)

        return x_offset, y_offset

    def calc_fleet_size(self, alien_w, screen_w, alien_h, screen_h):
        fleet_w = screen_w // alien_w
        fleet_h = (screen_h // 2) // alien_h - 1

        if fleet_w % 2 == 0:
            fleet_w -= 1
        else:
            fleet_w -= 2

        if fleet_h % 2 == 0:
            fleet_h -= 1
        else:
            fleet_h -= 2

        return int(fleet_w), int(fleet_h)

    def _create_alien(self, current_x: int, current_y: int):
        new_alien = Alien(self, current_x, current_y)
        self.fleet.add(new_alien)

    def check_fleet_edges(self):
        for alien in self.fleet:
            if alien.check_edges():
                self.drop_fleet()
                self.fleet_direction *= -1
                break

    def drop_fleet(self):
        for alien in self.fleet:
            alien.y += self.fleet_drop_speed

    def update_fleet(self):
        self.check_fleet_edges()
        self.fleet.update()

    def draw(self):
        for alien in self.fleet:
            alien.draw_alien()

    def check_collisions(self, other_group):
        return pygame.sprite.groupcollide(
            self.fleet, other_group, True, True
        )

    def check_bottom(self):
        for alien in self.fleet:
            if alien.rect.bottom >= self.settings.screen_height:
                return True
        return False

    def check_destroyed(self):
        return len(self.fleet) == 0
