# How Neon Defender works

Start with [`alien_invasion.py`](alien_invasion.py). The last two lines create an `AlienInvasion` object and call `run_game()` when you execute the file. A class describes a job and the data it needs. An object is one instance of that class. There is one game, one player ship, and an `Alien` object for every invader you see.

## Startup and the main loop

`AlienInvasion.__init__()` selects mixer settings before `pygame.init()`, creates the display, and sets the caption from `Settings.name`. It loads the background and gives the relevant objects shared access to the display, settings, or `GameStats`. `GameAudio.__init__()` loads individual sound effects once if a mixer is available.

`AlienInvasion.run_game()` does three main jobs on each frame.

1. `_check_events()` reads the queue Pygame fills with key presses, releases, mouse clicks, and window events.
2. `_update_gameplay()` moves the ship, the lasers, and the fleet, then checks collisions. It does this only when `GameStats.game_active` is true.
3. `_updated_screen()` draws the current screen and `pygame.display.flip()` presents the completed frame. `Clock.tick(Settings.FPS)` caps the game at 60 frames per second. Cleanup stops music and calls `pygame.quit()` when the loop ends.

## Source map

| Feature | File and code | How it works |
| --- | --- | --- |
| Shared settings | [`Settings.py`](Settings.py), `Settings.__init__()` | The game passes its `settings` object to modules that need dimensions, speeds, paths, or the value of an alien. `Settings` contains configuration. `GameStats` contains the current run's data. |
| Movement | [`alien_invasion.py`](alien_invasion.py), `AlienInvasion._check_keydown_events()`, `_check_keyup_events()`, and `_sync_movement()`; [`ship.py`](ship.py), `Ship.update()` | Presses and releases set the ship's direction flags from the whole set of held direction keys. `Ship` keeps a fractional horizontal position for smooth speed increases and rounds it for drawing. It clamps the position so the whole ship rectangle stays inside the edges. |
| Sprite groups and lasers | [`arsenal.py`](arsenal.py), `ShipArsenal.fire_bullet()` and `_remove_bullets_offscreen()`; [`bullet.py`](bullet.py), `Bullet.__init__()` and `update()` | A Pygame sprite has an image and a bounding rectangle; a group can hold and update many sprites together. The arsenal creates a laser at the ship's nose when fewer than five are active, and removes projectiles after they leave the playfield. The fleet keeps its own separate group. |
| Wedge | [`alien_fleet.py`](alien_fleet.py), `AlienFleet.create_fleet()` | The width of a row is one sprite width plus the remaining `(count - 1)` center-to-center spacings. Subtract half of that width from the screen center to get the starting x coordinate. The five rows have 9, 7, 5, 3, and 1 aliens. Their starting y positions leave room for the HUD. |
| Fleet motion and animation | [`alien_fleet.py`](alien_fleet.py), `AlienFleet.update_fleet()`; [`alien.py`](alien.py), `Alien.check_edges()` and `update()` | Before moving, each alien checks whether its next step would hit the boundary in the current direction. If one would, the fleet reverses and every alien drops. One shared frame index alternates between the two images every 12 gameplay updates. |
| Laser hits and score | [`alien_fleet.py`](alien_fleet.py), `AlienFleet.check_collisions()`; [`alien_invasion.py`](alien_invasion.py), `AlienInvasion._check_collisions()`; [`game_stats.py`](game_stats.py), `GameStats.add_score()` | Pygame compares projectile and alien rectangles. For each removed alien, the fleet returns one impact center. The game multiplies the number of centers by `Settings.alien_points` (100), so two lasers hitting the same alien in the same frame still count as one kill. |
| Explosions | [`explosion.py`](explosion.py), `Explosion.expired()` and `draw()`; [`alien_invasion.py`](alien_invasion.py), `AlienInvasion._check_collisions()` and `_updated_screen()` | Each impact creates a short-lived burst at the saved center. Its age controls the radius and transparency of the circle and sparks. The game draws the bursts before the active aliens, and drops expired bursts from the list. |
| Lives and difficulty | [`alien_invasion.py`](alien_invasion.py), `AlienInvasion._check_collisions()` and `_reset_wave()`; [`game_stats.py`](game_stats.py), `GameStats.lose_life()` and `advance_level()`; [`Settings.py`](Settings.py), `Settings.increase_difficulty()` | A ship overlap or a bottom breach takes exactly one life per update. If lives remain, the ship recenters and the wedge resets. When the fleet is cleared, the level goes up and the speeds increase by 10 percent until they reach their caps of 18, 30, and 18 pixels per update for the ship, laser, and fleet. |
| State and replay | [`game_stats.py`](game_stats.py), `GameState` plus `GameStats.reset_stats()` and `lose_life()`; [`alien_invasion.py`](alien_invasion.py), `AlienInvasion._start_game()` and `_perform_action()` | `WAITING` displays the title screen. Play enters `PLAYING`; the final loss enters `GAME_OVER`. Replay runs the same start routine as Play. It resets score, level, lives, speed, movement, lasers, explosions, and fleet position. The persistent record carries across runs. |
| Menu and buttons | [`interface.py`](interface.py), `Interface.draw_menu()`, `draw_game_over()`, and `action_at()`; [`button.py`](button.py), `Button.draw_button()` and `is_clicked()` | The interface uses separate button rectangles for each screen. The draw method checks the pointer for hover feedback; `AlienInvasion._check_events()` acts on a left mouse press and checks the button at that position once. Keyboard shortcuts use the same `_perform_action()` method. |
| Dashboard | [`hud.py`](hud.py), `HUD.__init__()` and `draw()`; [`alien_invasion.py`](alien_invasion.py), `AlienInvasion._updated_screen()` | `HUD` reads the current score, record, level, and lives from `GameStats` each frame. It scales the ship artwork for the lives icons. Gameplay is clipped below the 104-pixel dashboard so effects and projectiles stay out of that space. |
| Local record | [`game_stats.py`](game_stats.py), `GameStats.read_high_score()`, `update_high_score()`, `save_high_score()`, and `_score_lock()` | A new record updates the HUD in memory and is written to the ignored `.neon_defender/high_score.json`. A lock gives one running copy of the game at a time access to compare and save the record. The save is written to a temporary JSON file, then moved over the previous save so a partial write leaves the previous file readable. The tracked `high_score.json` supplies the starting record. |
| Sound and music | [`audio.py`](audio.py), `GameAudio.play_laser()`, `play_explosion()`, `play_click()`, `play_gameplay_music()`, and `play_game_over_music()` | The short effects use independent mixer channels. There is one `pygame.mixer.music` stream. `_play_music()` stops the current track and loops the replacement. A nonfatal loss, a wave change, and returning to the menu from game over do not replace the current track. |
| Asset locations | [`Settings.py`](Settings.py), `Settings.__init__()`; [`button.py`](button.py), `ui_font()`; [`final_audio_assets.py`](final_audio_assets.py), `generate_assets()` | `Path(__file__).resolve().parent` finds the script directory even when the terminal is open elsewhere. Images and audio are files below `Assets`. Font selection asks the operating system for a web-safe family and can use Pygame's bundled fallback. The generators run separately from game startup. |

## Follow one shot through the game

Press Space. `AlienInvasion._check_keydown_events()` calls `Ship.fire()`, which delegates to `ShipArsenal.fire_bullet()`. A successful creation plays the laser sound. On later frames, `Bullet.update()` moves the rectangle upward. The fleet checks that rectangle against its aliens. A hit removes the colliding sprites, returns the invader's center, and causes `_check_collisions()` to update `GameStats` and start the burst and explosion sound. `HUD.draw()` reads the new total later in the same frame.

## Try small changes and troubleshoot

- Change `Settings.alien_points` to see how score is calculated. Restore 100 before a submission recording.
- Increase `Settings.alien_frame_ticks` to make the wing animation slower. Fleet movement speed is a separate setting.
- If art fails to load, check the path and exact capitalization in [`Settings.py`](Settings.py). Launching from another working directory should still use the same checkout assets.
- If audio is silent, check the system output and mixer, then test another application on the same device. The game still runs if Pygame cannot open a mixer.

## 15 instructor practice questions

1. **What does the game loop do each frame?** `AlienInvasion.run_game()` checks events, updates the simulation if a run is active, draws the screen, and limits the frame rate.
2. **Why use classes here?** Each object owns the fields and behavior for its part of the game. For example, `Ship` knows its image, rectangle, and movement, while `AlienFleet` knows the group and its common direction.
3. **How does the launch folder differ from the asset folder?** The launch folder belongs to the terminal. `Settings` builds asset paths from the source file, so both folders can differ.
4. **What keeps the ship from leaving the window?** `Ship.update()` clamps x between the left boundary and the window width minus the ship width.
5. **What happens if I press Space with five lasers already active?** `ShipArsenal.fire_bullet()` returns false. The projectile count stays at five and the key handler skips the laser sound.
6. **How do you center a row of aliens?** `AlienFleet.create_fleet()` calculates the row's total width and subtracts half of it from the midpoint before laying out evenly spaced rectangles.
7. **Why share one animation index among aliens?** The fleet advances it once per 12 gameplay updates. Every alien can reuse the same two cached image surfaces and update its pose together.
8. **How do you avoid awarding points twice for one alien?** `AlienFleet.check_collisions()` returns one center for each removed alien, even when several projectiles overlap it. Each center is worth 100 points.
9. **Why draw an explosion before the fleet?** Draw order controls which pixels appear in front. Drawing live aliens later keeps them visible above the fading effect.
10. **What happens to the level when a life is lost?** It stays the same on a nonfatal loss. The ship and fleet positions reset. Clearing the fleet is what advances the level.
11. **What prevents firing or movement on the title screen?** `GameStats.game_active` is false in `WAITING` and `GAME_OVER`. Both the gameplay update and the movement and fire inputs require active play.
12. **Why does holding the mouse give one click sound?** The game acts on the left `MOUSEBUTTONDOWN` event after checking an active button's rectangle. Hover rendering is separate.
13. **When does the new-record notice appear?** `GameStats` marks a new record when the current run exceeds the saved score. The game-over panel reads that flag and displays the message if earned.
14. **How does replay replace endgame music?** `_start_game()` selects gameplay music. `GameAudio._play_music()` stops the mixer stream, loads the gameplay file, and loops it from the start.
15. **Which data survive Play Again and a process restart?** `GameStats.reset_stats()` resets a run's counters. The high score stays in memory for replays and loads from the local JSON file on the next launch.
