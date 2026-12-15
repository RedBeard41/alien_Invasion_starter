"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Track game state, counters, and persistent high scores.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
from contextlib import contextmanager
from enum import Enum, auto
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
import warnings

if os.name == "nt":
    import msvcrt
else:
    import fcntl


PROJECT_ROOT = Path(__file__).resolve().parent


class GameState(Enum):
    """List the three screens that can receive input during a session."""

    WAITING = auto()
    PLAYING = auto()
    GAME_OVER = auto()


class GameStats:
    """Own the current run's score, lives, level, state, and record."""

    def __init__(self, ship_limit, high_score_file=None):
        """Set the starting ship count and load a record from the given or default path."""
        self.ship_limit = ship_limit
        self.seed_file = None
        if high_score_file is None:
            self.high_score_file = PROJECT_ROOT / ".neon_defender" / "high_score.json"
            self.seed_file = PROJECT_ROOT / "high_score.json"
        else:
            self.high_score_file = Path(high_score_file)
        self.high_score = 0
        self.reset_stats()
        self.state = GameState.WAITING

    def read_high_score(self):
        """Return a valid local record, the legacy seed, or zero for an unusable save."""
        try:
            with self._score_lock():
                return self._read_score_files()
        except OSError:
            return self._read_score_files()

    def _read_score_files(self):
        """Read the first valid record from the local save or the historical seed."""
        paths = (self.high_score_file, self.seed_file)
        for path in paths:
            if path is None:
                continue
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                value = data.get("high_score") if isinstance(data, dict) else None
                if type(value) is int and value >= 0:
                    return value
            except (OSError, ValueError):
                continue
        return 0

    @contextmanager
    def _score_lock(self):
        """Lock a sidecar file so two game windows cannot overwrite each other's record."""
        self.high_score_file.parent.mkdir(parents=True, exist_ok=True)
        lock_file = self.high_score_file.with_suffix(self.high_score_file.suffix + ".lock")
        with lock_file.open("a+b") as lock:
            lock.seek(0)
            if os.name == "nt":
                msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
            else:
                fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                if os.name == "nt":
                    msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    fcntl.flock(lock.fileno(), fcntl.LOCK_UN)

    def save_high_score(self):
        """Write the updated record atomically, keeping any higher record already on disk."""
        temporary_path = None
        try:
            with self._score_lock():
                self.high_score = max(self.high_score, self._read_score_files())
                with NamedTemporaryFile(
                    mode="w", encoding="utf-8", dir=self.high_score_file.parent,
                    prefix="score-", suffix=".tmp", delete=False,
                ) as output:
                    temporary_path = Path(output.name)
                    json.dump({"high_score": self.high_score}, output)
                temporary_path.replace(self.high_score_file)
        except OSError as error:
            warnings.warn(f"Could not save high score: {error}", RuntimeWarning)
        finally:
            if temporary_path is not None:
                try:
                    temporary_path.unlink(missing_ok=True)
                except OSError:
                    pass

    def update_high_score(self):
        """Persist the current score when it sets a new record."""
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()

    @property
    def game_active(self):
        """Return whether the game is in the playing state."""
        return self.state == GameState.PLAYING

    @property
    def waiting_to_start(self):
        """Return whether the main menu is visible."""
        return self.state == GameState.WAITING

    @property
    def new_high_score(self):
        """Return whether this run surpassed the record and still holds it."""
        return self.score > self.starting_high_score and self.score == self.high_score

    def reset_stats(self):
        """Restore the run counters and record baseline, then enter the playing state."""
        self.lives_remaining = self.ship_limit
        self.score = 0
        self.level = 1
        self.high_score = max(self.high_score, self.read_high_score())
        self.starting_high_score = self.high_score
        self.state = GameState.PLAYING

    def add_score(self, points):
        """Add the given number of points and update the record during active play."""
        if self.game_active:
            self.score += points
            self.update_high_score()

    def advance_level(self):
        """Add one level after the active fleet has been cleared."""
        if self.game_active:
            self.level += 1

    def lose_life(self):
        """Remove one life during play and enter game over after the last life."""
        if self.game_active:
            self.lives_remaining -= 1
            if self.lives_remaining == 0:
                self.state = GameState.GAME_OVER
