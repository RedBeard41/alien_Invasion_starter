"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Configure gameplay dimensions, difficulty, and paths to the original assets.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
from pathlib import Path


class Settings:
    """Provide static configuration and update movement speeds between waves."""

    def __init__(self):
        """Configure asset paths and starting values independently of the launch folder."""
        assets = Path(__file__).resolve().parent / "Assets"
        images = assets / "images"
        sounds = assets / "sound"
        self.name = "Neon Defender - Track 2"
        self.screen_width = 1200
        self.screen_height = 800
        self.FPS = 60
        self.hud_height = 104
        self.bg_file = images / "neon_background.png"
        self.ship_file = images / "neon_ship.png"
        self.ship_width = 100
        self.ship_height = 100
        self.bullet_file = images / "neon_laser.png"
        self.laser_sound = sounds / "neon_laser.wav"
        self.bullet_width = 22
        self.bullet_height = 72
        self.bullets_allowed = 5
        self.alien_frames = tuple(images / f"neon_alien_{index}.png" for index in (1, 2))
        self.explosion_sound = sounds / "neon_explosion.wav"
        self.button_sound = sounds / "neon_click.wav"
        self.gameplay_music = sounds / "neon_gameplay.wav"
        self.game_over_music = sounds / "neon_game_over.wav"
        self.alien_width = 44
        self.alien_height = 38
        self.alien_frame_ticks = 12
        self.alien_points = 100
        self.ship_lives = 3
        self.fleet_direction = 1
        self.fleet_drop_speed = 20
        self.speedup_scale = 1.1
        self.max_ship_speed = 18.0
        self.max_bullet_speed = 30.0
        self.max_fleet_speed = 18.0
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Restore the movement speeds used on the first wave of a new run."""
        self.ship_speed = 5.0
        self.bullet_speed = 7.0
        self.fleet_speed = 1.0

    def increase_difficulty(self):
        """Increase speeds by ten percent up to safe movement limits."""
        # Keep movement steps small enough for discrete sprite collision checks.
        self.ship_speed = min(self.ship_speed * self.speedup_scale, self.max_ship_speed)
        self.bullet_speed = min(self.bullet_speed * self.speedup_scale, self.max_bullet_speed)
        self.fleet_speed = min(self.fleet_speed * self.speedup_scale, self.max_fleet_speed)
