"""
Program Name: Neon Defender - Track 2
Author: Xavier Chitison
Purpose: Exercise gameplay, menus, scoring, and sound under SDL's test drivers.
Starter Code Links:
    https://github.com/RedBeard41/alien_Invasion_starter
    https://github.com/XavierChitison/alien_Invasion_starter
Date Updated: 2026-12-15
"""
import ast
from concurrent.futures import ThreadPoolExecutor
from contextlib import chdir
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from threading import Barrier
import unittest
from unittest.mock import patch

import pygame

from alien_invasion import AlienInvasion
from button import ui_font
from game_stats import GameState, GameStats


ROOT = Path(__file__).resolve().parents[1]


class GameTests(unittest.TestCase):
    """Check game behavior with the real Pygame assets and isolated score files."""

    @classmethod
    def setUpClass(cls):
        """Use dummy display and mixer drivers so the tests need no hardware."""
        cls.drivers = patch.dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
        cls.drivers.start()
        cls.addClassCleanup(cls.drivers.stop)

    def setUp(self):
        """Open a fresh game with an empty temporary high-score file location."""
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.score_file = Path(workspace.name) / "high_score.json"
        self.game = AlienInvasion(self.score_file)
        self.addCleanup(pygame.quit)
        pygame.event.clear()

    def _key(self, key, event_type=pygame.KEYDOWN):
        """Send a keyboard event through the same queue the main loop uses."""
        pygame.event.post(pygame.event.Event(event_type, key=key))
        self.game._check_events()

    def _click(self, action, button=1, event_type=pygame.MOUSEBUTTONDOWN):
        """Send a mouse event at the center of the chosen visible button."""
        target = self.game.interface.buttons[self.game.stats.state][action].rect.center
        pygame.event.post(pygame.event.Event(event_type, button=button, pos=target))
        self.game._check_events()

    def _hit_ship(self):
        """Move an alien onto the ship and let normal collision handling take a life."""
        invader = next(iter(self.game.fleet.aliens))
        invader.rect.center = self.game.ship.rect.center
        self.game._check_collisions()

    def _hit_alien(self, alien, shots=1):
        """Fire the requested number of lasers and place them on the same invader."""
        for _ in range(shots):
            self._key(pygame.K_SPACE)
        for bullet in self.game.arsenal.arsenal:
            bullet.rect.center = alien.rect.center
        self.game._check_collisions()

    def test_main_menu_and_single_click(self):
        """Render the initial caption and menu, freeze gameplay, and accept only a left press."""
        game = self.game
        initial_ship = game.ship.rect.copy()
        initial_aliens = [alien.rect.copy() for alien in game.fleet.aliens]
        self.assertEqual(pygame.display.get_caption()[0], "Neon Defender - Track 2")
        self.assertEqual(game.stats.state, GameState.WAITING)
        game._updated_screen()
        self.assertNotEqual(game.screen.get_at((410, 490)), game.bg.get_at((410, 490)))
        self._key(pygame.K_RIGHT)
        self._key(pygame.K_SPACE)
        self._click("play", button=3)
        self._click("play", event_type=pygame.MOUSEBUTTONUP)
        game._update_gameplay()
        self.assertEqual(initial_ship, game.ship.rect)
        self.assertEqual(initial_aliens, [alien.rect for alien in game.fleet.aliens])
        self.assertFalse(game.arsenal.arsenal)
        self.assertFalse(pygame.mixer.music.get_busy())

        with patch.object(game.audio, "play_click", wraps=game.audio.play_click) as click:
            self._click("play")
            game._check_events()
            click.assert_called_once_with()
            self.assertGreater(game.audio.click.get_num_channels(), 0)
        self.assertEqual(game.stats.state, GameState.PLAYING)
        self.assertEqual(game.stats.lives_remaining, 3)

    def test_ship_movement_aliases_and_screen_boundaries(self):
        """Keep simultaneous movement aliases responsive and clamp both screen edges."""
        game = self.game
        self._key(pygame.K_RETURN)
        self._key(pygame.K_a)
        self._key(pygame.K_LEFT)
        self._key(pygame.K_a, pygame.KEYUP)
        start = game.ship.rect.x
        game._update_gameplay()
        self.assertLess(game.ship.rect.x, start)
        for _ in range(250):
            game.ship.update()
        self.assertEqual(game.ship.rect.left, game.arena.left)
        self._key(pygame.K_LEFT, pygame.KEYUP)
        self._key(pygame.K_d)
        for _ in range(250):
            game.ship.update()
        self.assertEqual(game.ship.rect.right, game.arena.right)
        pygame.event.post(pygame.event.Event(pygame.WINDOWFOCUSLOST))
        game._check_events()
        self.assertFalse(game.ship.moving_right)

    def test_projectile_limit_sound_and_cleanup(self):
        """Play the laser only for successful shots and clean up beyond the HUD."""
        game = self.game
        self._click("play")
        with patch.object(game.audio, "play_laser", wraps=game.audio.play_laser) as sound:
            for _ in range(game.settings.bullets_allowed + 2):
                self._key(pygame.K_SPACE)
            self.assertEqual(sound.call_count, game.settings.bullets_allowed)
            self.assertGreater(game.audio.laser.get_num_channels(), 0)
        bullets = game.arsenal.arsenal.sprites()
        self.assertEqual(len(bullets), game.settings.bullets_allowed)
        start = bullets[0].rect.y
        self.assertEqual(bullets[0].rect.midbottom, game.ship.rect.midtop)
        game.arsenal.update_arsenal()
        self.assertLess(bullets[0].rect.y, start)
        for bullet in bullets:
            bullet.y = game.arena.top - bullet.rect.height + 2
        game.arsenal.update_arsenal()
        self.assertFalse(game.arsenal.arsenal)

    def test_wedge_frames_edge_drop_and_turn(self):
        """Keep all five rows centered and share each wing pose across the fleet."""
        game = self.game
        self._click("play")
        fleet = game.fleet
        rows = {}
        for alien in fleet.aliens:
            rows.setdefault(alien.rect.top, []).append(alien.rect)
        self.assertEqual([len(row) for row in rows.values()], [9, 7, 5, 3, 1])
        for row in rows.values():
            self.assertEqual((row[0].left + row[-1].right) // 2, game.arena.centerx)
        self.assertGreater(min(rows), game.settings.hud_height)
        for _ in range(game.settings.alien_frame_ticks):
            fleet.update_fleet()
        self.assertEqual(fleet.frame_index, 1)
        self.assertTrue(all(alien.image is fleet.frames[1] for alien in fleet.aliens))
        for side in (1, -1):
            fleet.create_fleet()
            fleet.fleet_direction = side
            edge = next(iter(fleet.aliens))
            edge.x = game.arena.right - edge.rect.width if side == 1 else game.arena.left
            edge.rect.x = round(edge.x)
            before = [(alien, alien.rect.y) for alien in fleet.aliens]
            fleet.update_fleet()
            self.assertEqual(fleet.fleet_direction, -side)
            for alien, y in before:
                self.assertEqual(alien.rect.y, y + game.settings.fleet_drop_speed)

    def test_collision_score_explosion_hud_and_persistence(self):
        """Award one enemy once, render its effect below the fleet, and save immediately."""
        game = self.game
        self._click("play")
        game._updated_screen()
        original_hud = pygame.image.tobytes(game.screen.subsurface((0, 0, 1200, 104)), "RGB")
        target = next(iter(game.fleet.aliens))
        with patch.object(game.audio, "play_explosion", wraps=game.audio.play_explosion) as burst:
            self._hit_alien(target, shots=2)
            game._check_collisions()
            burst.assert_called_once_with()
            self.assertGreater(game.audio.explosion.get_num_channels(), 0)
        self.assertEqual(len(game.fleet.aliens), 24)
        self.assertFalse(game.arsenal.arsenal)
        self.assertEqual(game.stats.score, game.settings.alien_points)
        self.assertEqual(game.stats.high_score, game.stats.score)
        self.assertTrue(game.stats.new_high_score)
        self.assertEqual(len(game.explosions), 1)
        effect = game.explosions[0]
        layers = []
        with (
            patch.object(effect, "draw", side_effect=lambda *args: layers.append("explosion")),
            patch.object(game.fleet, "draw", side_effect=lambda: layers.append("fleet")),
        ):
            game._updated_screen()
        self.assertEqual(layers, ["explosion", "fleet"])
        game._updated_screen()
        current_hud = pygame.image.tobytes(game.screen.subsurface((0, 0, 1200, 104)), "RGB")
        self.assertNotEqual(original_hud, current_hud)
        center_x, center_y = effect.center
        area = (center_x - 9, center_y - 9, 18, 18)
        self.assertNotEqual(
            pygame.image.tobytes(game.screen.subsurface(area), "RGB"),
            pygame.image.tobytes(game.bg.subsurface(area), "RGB"),
        )
        effect.started_at -= effect.duration_ms
        game._updated_screen()
        self.assertFalse(game.explosions)
        pygame.quit()
        reopened = AlienInvasion(self.score_file)
        self.assertEqual(reopened.stats.high_score, game.settings.alien_points)
        self.assertFalse(reopened.stats.new_high_score)

    def test_wave_clear_scores_and_increases_level_and_speed(self):
        """Use the last enemy's destruction to trigger a faster fresh 25-alien wave."""
        game = self.game
        self._click("play")
        game.fleet.aliens.remove(game.fleet.aliens.sprites()[:-1])
        last = next(iter(game.fleet.aliens))
        initial = (game.settings.ship_speed, game.settings.bullet_speed, game.settings.fleet_speed)
        with patch.object(pygame.mixer.music, "load") as load:
            self._hit_alien(last)
            load.assert_not_called()
            self.assertTrue(pygame.mixer.music.get_busy())
        self.assertEqual(game.stats.score, 100)
        self.assertEqual(game.stats.level, 2)
        self.assertEqual(len(game.fleet.aliens), 25)
        self.assertFalse(game.arsenal.arsenal)
        advanced = (game.settings.ship_speed, game.settings.bullet_speed, game.settings.fleet_speed)
        for old, new in zip(initial, advanced):
            self.assertAlmostEqual(new, old * game.settings.speedup_scale)
        for _ in range(70):
            game.settings.increase_difficulty()
        self.assertEqual(game.settings.ship_speed, game.settings.max_ship_speed)
        self.assertEqual(game.settings.bullet_speed, game.settings.max_bullet_speed)
        self.assertEqual(game.settings.fleet_speed, game.settings.max_fleet_speed)

    def test_lives_game_over_menu_music_and_multiple_restarts(self):
        """Check both loss conditions, music continuity, and fresh repeated runs."""
        game = self.game
        music = pygame.mixer.music
        with (
            patch.object(music, "load", wraps=music.load) as load,
            patch.object(music, "play", wraps=music.play) as play,
            patch.object(music, "stop", wraps=music.stop) as stop,
        ):
            self._click("play")
            self.assertTrue(music.get_busy())
            self._hit_alien(next(iter(game.fleet.aliens)))
            self._hit_ship()
            self.assertEqual(game.stats.lives_remaining, 2)
            alien = next(iter(game.fleet.aliens))
            alien.rect.bottom = game.arena.bottom
            game._check_collisions()
            self.assertEqual(game.stats.lives_remaining, 1)
            self.assertEqual(game.stats.state, GameState.PLAYING)
            self.assertEqual(load.call_count, 1)
            self.assertEqual(stop.call_count, 1)
            self.assertTrue(music.get_busy())

            game.stats.advance_level()
            game.settings.increase_difficulty()
            self._key(pygame.K_d)
            self._key(pygame.K_SPACE)
            self._hit_ship()
            self.assertEqual(game.stats.state, GameState.GAME_OVER)
            self.assertEqual(game.stats.lives_remaining, 0)
            self.assertTrue(game.stats.new_high_score)
            self.assertTrue(music.get_busy())
            game._updated_screen()
            frozen = (game.ship.rect.copy(), [alien.rect.copy() for alien in game.fleet.aliens])
            self._key(pygame.K_a)
            self._key(pygame.K_SPACE)
            game._update_gameplay()
            self.assertEqual(frozen, (game.ship.rect, [alien.rect for alien in game.fleet.aliens]))
            self.assertFalse(game.arsenal.arsenal)

            self._click("menu")
            self.assertEqual(game.stats.state, GameState.WAITING)
            self.assertTrue(music.get_busy())
            self.assertEqual(load.call_count, 2)
            self._click("play")
            for restart in range(3):
                self.assertEqual((game.stats.score, game.stats.lives_remaining, game.stats.level), (0, 3, 1))
                self.assertEqual((game.settings.ship_speed, game.settings.bullet_speed, game.settings.fleet_speed),
                                 (5.0, 7.0, 1.0))
                self.assertFalse(game.stats.new_high_score)
                self.assertFalse(game.explosions)
                self.assertFalse(game.arsenal.arsenal)
                self.assertFalse(game.movement_keys)
                self.assertEqual(game.ship.rect.midbottom, game.arena.midbottom)
                self.assertEqual(len(game.fleet.aliens), 25)
                self.assertEqual(game.fleet.frame_index, 0)
                self.assertTrue(music.get_busy())
                if restart < 2:
                    for _ in range(3):
                        self._hit_ship()
                    self._click("play")

        self.assertEqual(
            [call.args[0] for call in load.call_args_list],
            [str(game.settings.gameplay_music), str(game.settings.game_over_music)] * 3
            + [str(game.settings.gameplay_music)],
        )
        self.assertEqual(stop.call_count, load.call_count)
        self.assertTrue(all(call.kwargs == {"loops": -1} for call in play.call_args_list))

    def test_quitting_from_each_state(self):
        """Close the game from either button, a key during play, or a window event."""
        game = self.game
        self._click("quit")
        self.assertFalse(game.running)
        game.running = True
        self._click("play")
        self._key(pygame.K_ESCAPE)
        self.assertFalse(game.running)
        game.running = True
        for _ in range(3):
            self._hit_ship()
        self._click("quit")
        self.assertFalse(game.running)
        game.running = True
        pygame.event.post(pygame.event.Event(pygame.QUIT))
        game.run_game()
        self.assertFalse(pygame.get_init())

    def test_no_audio_driver_and_foreign_working_directory(self):
        """Execute the real entry point from another folder with an invalid device."""
        script = (
            "import sys, runpy, pygame\n"
            "from pathlib import Path\n"
            "path = Path(sys.argv[1])\n"
            "sys.path.insert(0, str(path.parent))\n"
            "import alien_invasion\n"
            "game = alien_invasion.AlienInvasion(Path.cwd() / 'score.json')\n"
            "assert pygame.mixer.get_init() is None\n"
            "game._updated_screen()\n"
            "game._perform_action('play')\n"
            "game._check_keydown_events(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))\n"
            "game.audio.play_explosion()\n"
            "game.audio.play_game_over_music()\n"
            "pygame.quit()\n"
            "hook = pygame.display.set_mode\n"
            "def display_mode(*args, **kwargs):\n"
            "    screen = hook(*args, **kwargs)\n"
            "    pygame.event.post(pygame.event.Event(pygame.QUIT))\n"
            "    return screen\n"
            "pygame.display.set_mode = display_mode\n"
            "runpy.run_path(str(path), run_name='__main__')\n"
        )
        result = subprocess.run(
            [sys.executable, "-c", script, str(ROOT / "alien_invasion.py")],
            cwd=self.score_file.parent, env={**os.environ, "SDL_AUDIODRIVER": "invalid"},
            capture_output=True, text=True, timeout=15,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_bundled_font_fallback(self):
        """Render legible text with the built-in font after disabling system matches."""
        with patch.object(pygame.font, "match_font", return_value=None):
            self.assertGreater(
                ui_font(24, bold=True).render("Neon Defender", True, "white").get_width(), 0,
            )


class ProjectTests(unittest.TestCase):
    """Check source documentation and score-file compatibility without a window."""

    def test_legacy_seed_and_invalid_score_recovery(self):
        """Keep the historical JSON as a seed and replace an unusable working save."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            seed = root / "high_score.json"
            seed.write_text('{"high_score": 9800}', encoding="utf-8")
            with patch("game_stats.PROJECT_ROOT", root), chdir(root.parent):
                stats = GameStats(3)
                self.assertEqual(stats.high_score, 9800)
                stats.high_score_file.write_text("broken", encoding="utf-8")
                stats.reset_stats()
                stats.add_score(9900)
                self.assertEqual(json.loads(seed.read_text(encoding="utf-8"))["high_score"], 9800)
                self.assertEqual(GameStats(3).high_score, 9900)
                result = subprocess.run(
                    [sys.executable, "-c",
                     "import sys; from game_stats import GameStats; "
                     "print(GameStats(3, sys.argv[1]).high_score)", str(stats.high_score_file)],
                    cwd=ROOT, capture_output=True, text=True, timeout=15, check=True,
                )
                self.assertEqual(result.stdout.strip(), "9900")

    def test_simultaneous_high_scores_keep_the_larger_record(self):
        """Save from two independent games that started with the same stale record."""
        with tempfile.TemporaryDirectory() as directory:
            save = Path(directory) / "score.json"
            first, second = GameStats(3, save), GameStats(3, save)
            barrier = Barrier(2)

            def finish_run(stats, score):
                """Wait for the other run before awarding this run's score."""
                stats.reset_stats()
                barrier.wait(timeout=5)
                stats.add_score(score)

            with ThreadPoolExecutor(max_workers=2) as executor:
                higher = executor.submit(finish_run, first, 400)
                lower = executor.submit(finish_run, second, 100)
                higher.result(timeout=15)
                lower.result(timeout=15)
            self.assertEqual(GameStats(3, save).high_score, 400)

    def test_python_syntax_and_documentation(self):
        """Compile every project script and require docstrings on all authored definitions."""
        files = sorted(ROOT.glob("*.py")) + sorted((ROOT / "tests").rglob("*.py"))
        self.assertTrue(files)
        for file in files:
            with self.subTest(file=file.name):
                text = file.read_text(encoding="utf-8")
                compile(text, str(file), "exec")
                tree = ast.parse(text)
                header = ast.get_docstring(tree)
                self.assertIsNotNone(header)
                self.assertIn("Program Name: Neon Defender - Track 2", header)
                self.assertIn("Author: Xavier Chitison", header)
                self.assertIn("Purpose:", header)
                self.assertIn("Starter Code Links:", header)
                self.assertRegex(header, r"Date Updated: \d{4}-\d{2}-\d{2}")
                for node in ast.walk(tree):
                    if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                        self.assertTrue(ast.get_docstring(node), f"{file.name}:{node.lineno}: {node.name}")


if __name__ == "__main__":
    unittest.main()
