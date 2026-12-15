"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Play optional sound effects and one looping music stream.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""

import warnings

import pygame


class GameAudio:
    """Keep sound effects independent of the current music track."""

    def __init__(self, settings):
        """Load effects from settings once, allowing silent play without audio."""
        self.settings = settings
        self.laser = self.explosion = self.click = None
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
        except pygame.error:
            return

        pygame.mixer.set_num_channels(24)
        self.laser = self._load_effect(settings.laser_sound, 0.32)
        self.explosion = self._load_effect(settings.explosion_sound, 0.42)
        self.click = self._load_effect(settings.button_sound, 0.33)

    def _load_effect(self, path, volume):
        """Return the sound at the requested gain, or None if it cannot load."""
        try:
            sound = pygame.mixer.Sound(str(path))
        except (OSError, pygame.error) as error:
            warnings.warn(f"Could not load {path.name}: {error}", RuntimeWarning)
            return None
        sound.set_volume(volume)
        return sound

    def play_laser(self):
        """Play the Milestone 1 laser effect after a successful shot."""
        if self.laser is not None:
            self.laser.play()

    def play_explosion(self):
        """Play the Milestone 2 burst once for a destroyed alien."""
        if self.explosion is not None:
            self.explosion.play()

    def play_click(self):
        """Play one UI blip and return its channel, if one is available."""
        if self.click is not None:
            return self.click.play()
        return None

    def _play_music(self, path, volume):
        """Replace the current track and loop the new WAV at the given gain."""
        if not pygame.mixer.get_init():
            return
        self.stop()
        try:
            pygame.mixer.music.load(str(path))
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.play(loops=-1)
        except (OSError, pygame.error) as error:
            warnings.warn(f"Could not play {path.name}: {error}", RuntimeWarning)

    def play_gameplay_music(self):
        """Start the gameplay loop from its first beat at the start of a run."""
        self._play_music(self.settings.gameplay_music, 0.36)

    def play_game_over_music(self):
        """Replace the gameplay track with the looping endgame theme."""
        self._play_music(self.settings.game_over_music, 0.27)

    def stop(self):
        """Stop the music stream while allowing any short effects to finish."""
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
