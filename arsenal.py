import pygame
import settings
from bullet import Bullet
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Arsenal:
    def __init__(self, game: "AlienInvasion"):
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()

    def update_arsenal(self):
        self.arsenal.update()
        self._remove_offscreen_bullets()

    def _remove_offscreen_bullets(self):
        for bullet in self.arsenal.copy():
            if bullet.rect.bottom <= 0:
                self.arsenal.remove(bullet)

    def draw(self):
        for bullet in self.arsenal:
            bullet.draw_bullet()

    def fire_bullet(self):

        if len(self.arsenal) + 2 <= self.settings.bullet_amount:
            left_bullet = Bullet(self.game)
            right_bullet = Bullet(self.game)

            offset = left_bullet.rect.width // 2 + 4

            left_bullet.rect.centerx = self.game.ship.rect.centerx - offset
            right_bullet.rect.centerx = self.game.ship.rect.centerx + offset

            self.arsenal.add(left_bullet, right_bullet)
        return True

        return False