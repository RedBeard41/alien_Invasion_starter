import json

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class GameStats():
    """Track the player's lives, score, and level."""

    def __init__(self, game: 'AlienInvasion') -> None:
        self.game = game
        self.settings = game.settings
        self.max_score = 0
        self.init_saved_scores()
        self.reset_stats()


    def init_saved_scores(self):
   
        self.path = self.settings.scores_file

        if self.path.exists() and self.path.stat().st_size > 0:
            try:
                with self.path.open("r") as file:
                    scores = json.load(file)
                self.hi_score = scores.get("hi_score", 0)
            except (json.JSONDecodeError, OSError):
                self.hi_score = 0
                self.save_scores()
        else:
            self.hi_score = 0
            self.save_scores()

    def save_scores(self) -> None:
        """Save the high score to a JSON file."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        scores = {"hi_score": self.hi_score}
        self.path.write_text(json.dumps(scores))


    def reset_stats(self):
        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1

    def update(self, collisions):
        self._update_score(collisions)
        self._update_max_score()
        self._update_hi_score()

    def _update_max_score(self) -> None:
        if self.score > self.max_score:
            self.max_score = self.score
       

    def _update_hi_score(self) -> None:
        if self.score > self.hi_score:
            self.hi_score = self.score
       

    def _update_score(self, collisions) -> None:
        for alien in collisions.values():
            self.score += self.settings.alien_points
       

    def update_level(self) -> None:
        self.level += 1
        