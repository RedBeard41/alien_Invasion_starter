# Neon Defender rubric checklist

**Xavier Chitison · Track 2 — Custom Game Assets**

Submission remains open until the actual unlisted demo URLs are in the README. `PASS` means the requirement has supporting evidence below. `FAIL` means an implementation or verification failed. `MANUAL VERIFICATION REQUIRED` identifies evidence or a submission action still due.

Automated test names below refer to [`tests/test_neon_defender.py`](tests/test_neon_defender.py). Run the whole suite from the project folder with `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` on Windows or `.venv/bin/python -m unittest discover -s tests -v` on macOS. Windows verification used Python 3.12.10 and Pygame 2.6.1.

## Global requirements

| Requirement | Status | Source and symbol | Verification evidence | Remaining action |
| --- | --- | --- | --- | --- |
| Build on the existing Track 2 branch and preserve November history | PASS | [Branch history](https://github.com/XavierChitison/alien_Invasion_starter/commits/track_2_assets) | Starting head `3a6cbe1` matched the supplied project. History contains Nov. 13 Milestone 1 and Nov. 29 Milestone 2 commits. | — |
| Use source-relative pathlib paths and exact asset capitalization | PASS | [`Settings.py`](Settings.py), `Settings.__init__()`; [`game_stats.py`](game_stats.py), `GameStats.__init__()`; asset generators | `test_no_audio_driver_and_foreign_working_directory` launched the entry point from a temporary working directory. The checked-in paths use the exact asset names and case. | — |
| Keep original and newly generated assets available at launch | PASS | [`asset_generator.py`](asset_generator.py), [`milestone_2_assets.py`](milestone_2_assets.py), [`final_audio_assets.py`](final_audio_assets.py), `generate_assets()` | Neon PNGs and WAVs are present under `Assets`. Generator calls are absent from the normal game entry point. | — |
| Complete Python headers, docstrings, and syntax validation | PASS | Every Python module, class, constructor, method, property, and function | `test_python_syntax_and_documentation` compiled every project and test script and checked the headers and definition docstrings. | — |
| Use a clean environment and a frozen requirements file with Pygame | PASS | [`requirements.txt`](requirements.txt) | A clean `.venv` installed Pygame. Regenerating with `pip freeze` reproduced the single pin `pygame==2.6.1`. | — |
| Ignore caches, environments, editor files, OS debris, temporary files, and runtime scores | PASS | [`.gitignore`](.gitignore); [`game_stats.py`](game_stats.py), `GameStats.save_high_score()` | `git check-ignore` matched samples for every required pattern and the local score. A tracked-file check found no prohibited cache or runtime files. | — |
| Preserve the tracked score and save later records outside tracked files | PASS | [`high_score.json`](high_score.json); [`game_stats.py`](game_stats.py), `GameStats.read_high_score()`, `save_high_score()`, and `_score_lock()` | `test_legacy_seed_and_invalid_score_recovery` checked migration and corrupt-save recovery. A separate-process test wrote and reopened a record and confirmed the tracked seed stayed at 9,800. The suite also exercises concurrent saves through `test_simultaneous_high_scores_keep_the_larger_record`. | — |
| Credit original assets, starter code, and retained Silkscreen license | PASS | [`README.md`](README.md), Assets and credits; [`OFL.txt`](Assets/Fonts/Silkscreen/OFL.txt) | Credits identify the generators, both repositories, and the bundled legacy font license. | — |

## Milestone 1

| Requirement | Status | Source and symbol | Verification evidence | Remaining action |
| --- | --- | --- | --- | --- |
| Custom ship, starfield, and laser artwork share the neon theme | PASS | [`asset_generator.py`](asset_generator.py), `generate_assets()`; [`ship.py`](ship.py), `Ship.__init__()`; [`arsenal.py`](arsenal.py), `ShipArsenal.__init__()` | Checked-in artwork is the original Track 2 neon set. The menu uses the original player art. | — |
| Caption and normal launch | PASS | [`alien_invasion.py`](alien_invasion.py), `AlienInvasion.__init__()` and `run_game()` | `test_main_menu_and_single_click` checked `Neon Defender - Track 2` and the first render. The menu also opened on the native Windows SDL display. | — |
| Ship movement, screen limits, and keyboard behavior | PASS | [`alien_invasion.py`](alien_invasion.py), key handlers; [`ship.py`](ship.py), `Ship.update()` | `test_ship_movement_aliases_and_screen_boundaries` checked both edges, simultaneous movement aliases, and releasing movement on focus loss. | — |
| Projectile creation, successful-fire sound, and offscreen cleanup | PASS | [`arsenal.py`](arsenal.py), `ShipArsenal.fire_bullet()` and `_remove_bullets_offscreen()`; [`bullet.py`](bullet.py), `Bullet.update()`; [`audio.py`](audio.py), `GameAudio.play_laser()` | `test_projectile_limit_sound_and_cleanup` checked the muzzle, upward movement, five-shot cap, sound only on success, and cleanup above the playfield. Native testing also registered the laser on a mixer channel. | — |

## Milestone 2

| Requirement | Status | Source and symbol | Verification evidence | Remaining action |
| --- | --- | --- | --- | --- |
| Original alien frames and 25 ships in 9–7–5–3–1 wedge | PASS | [`milestone_2_assets.py`](milestone_2_assets.py), `draw_alien()`; [`alien_fleet.py`](alien_fleet.py), `AlienFleet.create_fleet()` | `test_wedge_frames_edge_drop_and_turn` counted and checked the centering of the five rows. The native screenshot includes the fleet. | — |
| Two-frame movement animation, lateral motion, edge reversal, and drop | PASS | [`alien_fleet.py`](alien_fleet.py), `AlienFleet.update_fleet()`; [`alien.py`](alien.py), `Alien.update()` and `check_edges()` | `test_wedge_frames_edge_drop_and_turn` verified the shared frame change and reversal and drop at both edges. | — |
| Laser hits, alien removal, and original explosion sound | PASS | [`alien_fleet.py`](alien_fleet.py), `AlienFleet.check_collisions()`; [`alien_invasion.py`](alien_invasion.py), `_check_collisions()`; [`audio.py`](audio.py), `GameAudio.play_explosion()` | `test_collision_score_explosion_hud_and_persistence` overlapped two shots on one alien and observed one kill, one score award, and one explosion sound. | — |
| Neon expanding effects underneath surviving aliens | PASS | [`explosion.py`](explosion.py), `Explosion.draw()` and `expired()`; [`alien_invasion.py`](alien_invasion.py), `_updated_screen()` | `test_collision_score_explosion_hud_and_persistence` checked visible pixels, draw order, and timed expiration. The native gameplay capture includes a burst. | — |
| Ship collisions, bottom breach, and life loss | PASS | [`ship.py`](ship.py), `Ship.check_collisions()`; [`alien_fleet.py`](alien_fleet.py), `AlienFleet.reached_bottom()`; [`alien_invasion.py`](alien_invasion.py), `_check_collisions()` | `test_lives_game_over_menu_music_and_multiple_restarts` exercised both loss conditions. | — |
| Wave progression and increasing difficulty | PASS | [`alien_invasion.py`](alien_invasion.py), `_check_collisions()`; [`game_stats.py`](game_stats.py), `GameStats.advance_level()`; [`Settings.py`](Settings.py), `Settings.increase_difficulty()` | `test_wave_clear_scores_and_increases_level_and_speed` cleared the last alien, checked level two, and observed a fresh, faster 25-alien wedge. Speeds have upper limits to keep collisions consistent on later waves. | — |

## Final interface, states, and scoring

| Requirement | Status | Source and symbol | Verification evidence | Remaining action |
| --- | --- | --- | --- | --- |
| Title, subtitle, ship artwork, animated stars, record, controls, Play, and Exit | PASS | [`interface.py`](interface.py), `Interface.draw_menu()` and `_draw_hero()` | Pygame SDL dummy-video interface check rendered the menu and ship artwork. | — |
| Existing Button class, hover effects, and clickable menu actions | PASS | [`button.py`](button.py), `Button.draw_button()` and `is_clicked()`; [`interface.py`](interface.py), `Interface.action_at()` | Pygame interface check exercised hover and menu/game-over hitboxes. | — |
| Web-safe fonts and reliable offline fallback | PASS | [`button.py`](button.py), `ui_font()` | Interface check exercised the bundled fallback. The font list tries Trebuchet MS, Verdana, and Arial. | — |
| Startup waits for Play and only active gameplay advances | PASS | [`game_stats.py`](game_stats.py), `GameState` and `GameStats.game_active`; [`alien_invasion.py`](alien_invasion.py), `_update_gameplay()` and `_check_keydown_events()` | `test_main_menu_and_single_click` and `test_lives_game_over_menu_music_and_multiple_restarts` checked inactive movement, fleet, and firing before Play and after game over. | — |
| Score, record, level, and lives use one source of truth | PASS | [`game_stats.py`](game_stats.py), `GameStats`; [`alien_invasion.py`](alien_invasion.py), `_check_collisions()` | Collision, wave, and replay tests checked all four fields through the `GameStats` instance shared by the HUD and simulation. | — |
| Four-section HUD with neon panels, custom life icons, and reserved space | PASS | [`hud.py`](hud.py), `HUD.draw()`; [`alien_invasion.py`](alien_invasion.py), `_updated_screen()` | `test_collision_score_explosion_hud_and_persistence` verified the display changes immediately with a hit. The native screenshot shows the four HUD panels, and gameplay clips below the 104-pixel dashboard. | — |
| Game over shows final score, record, level, conditional record indicator, and three actions | PASS | [`interface.py`](interface.py), `Interface.draw_game_over()` and `action_at()`; [`game_stats.py`](game_stats.py), `GameStats.lose_life()` | Native final-life capture shows the results, record message, and three actions. An additional SDL test rendered both record-indicator states. | — |
| Three lives, clean replay, repeated runs, Main Menu, and quitting in every state | PASS | [`alien_invasion.py`](alien_invasion.py), `_start_game()`, `_reset_wave()`, `_perform_action()`, `_check_events()`; [`game_stats.py`](game_stats.py), `GameStats.reset_stats()` | `test_lives_game_over_menu_music_and_multiple_restarts` checked three fresh starts, clean counters and sprites, and the menu transition. `test_quitting_from_each_state` checked keyboard, window, and button exits. | — |

## Audio

| Requirement | Status | Source and symbol | Verification evidence | Remaining action |
| --- | --- | --- | --- | --- |
| Distinct original button effect plays once per successful selection | PASS | [`final_audio_assets.py`](final_audio_assets.py), `build_click()`; [`alien_invasion.py`](alien_invasion.py), `_check_events()` and `_perform_action()`; [`audio.py`](audio.py), `GameAudio.play_click()` | `test_main_menu_and_single_click` verified a single click playback and no repeat on a later frame. Event handling ignored right clicks and button release. | — |
| Original gameplay and endgame tracks loop through one mixer stream | PASS | [`audio.py`](audio.py), `GameAudio._play_music()`; [`final_audio_assets.py`](final_audio_assets.py), `build_gameplay()` and `build_endgame()` | Both dummy and native SDL mixer checks stayed busy past the 15.000-second and 11.707-second WAV durations. | — |
| Gameplay music survives waves and nonfatal losses, and ends on the final loss | PASS | [`alien_invasion.py`](alien_invasion.py), `_start_game()` and `_check_collisions()`; [`audio.py`](audio.py), `GameAudio.play_gameplay_music()` | `test_lives_game_over_menu_music_and_multiple_restarts` checked the final track switch and uninterrupted nonfatal losses. A separate mixer check verified a wave clear did not stop or reload the track. | — |
| Endgame music continues on game over and Main Menu, then yields to Play or Play Again | PASS | [`alien_invasion.py`](alien_invasion.py), `_check_collisions()`, `_perform_action()`, and `_start_game()`; [`audio.py`](audio.py), `GameAudio.play_game_over_music()` | `test_lives_game_over_menu_music_and_multiple_restarts` checked exact track order and loop flags across game over, menu, and replays. Native SDL confirmed the endgame track kept its playback position across Main Menu and restarted gameplay from the beginning. | — |
| Missing audio device leaves the game playable | PASS | [`audio.py`](audio.py), `GameAudio.__init__()` and `_play_music()` | `test_no_audio_driver_and_foreign_working_directory` ran the actual game entry point with an invalid audio driver and confirmed visual and gameplay operations still work. | — |
| Real device playback, audible loops, and balanced volume | MANUAL VERIFICATION REQUIRED | [`audio.py`](audio.py), `GameAudio` effect gains and track volumes | Dummy mixer and WAV data checks verify that the assets load and play. | Listen on headphones or speakers to the click, laser, explosion, and both tracks, and check the recording's audio mix. |

## Submission and verification

| Requirement | Status | Source and symbol | Verification evidence | Remaining action |
| --- | --- | --- | --- | --- |
| Submission README, Windows and macOS launch instructions, controls, and tests | PASS | [`README.md`](README.md) | README includes setup, milestones, game states, credits, and the final video/slideshow links. | Milestone 1 and 2 links remain pending if required separately. |
| Native onscreen smoke test and actual screenshots | PASS | [`alien_invasion.py`](alien_invasion.py), `AlienInvasion.run_game()`; [README screenshots](README.md#screenshots) | Native Windows SDL captured all three game states after a real Play click, scoring hit, and final loss. | A separate native macOS smoke test is still unverified. |
| Capstone video and postmortem presentation guide | PASS | [`FINAL_DEMO_GUIDE.md`](FINAL_DEMO_GUIDE.md) | Guide covers the 2-minute live demo and 3-minute architectural postmortem, with final recording and slide links. | Confirm actual recording duration, spoken content, and audibility. |
| Beginner walkthrough with exact code references and 15 instructor questions | PASS | [`CODE_WALKTHROUGH.md`](CODE_WALKTHROUGH.md) | Explains initialization, loop, objects, modules, sprites, collision, assets, stats, and audio, with 15 numbered Q&As. | — |
| Meaningful tested commits on `track_2_assets` | PASS | [Track 2 branch history](https://github.com/XavierChitison/alien_Invasion_starter/commits/track_2_assets) | The audio, gameplay, and submission commits extend the existing November milestone history. The linked history is the publication record for the branch. | — |
| Milestone 1 unlisted video URL | MANUAL VERIFICATION REQUIRED | [`README.md`, `Milestone_1_Demo`](README.md#milestone_1_demo) | No URL was present in the branch README history. | Add and open the actual unlisted URL. |
| Milestone 2 unlisted video URL | MANUAL VERIFICATION REQUIRED | [`README.md`, `Milestone_2_Demo`](README.md#milestone_2_demo) | The prior README marked the URL as pending. | Add and open the actual unlisted URL. |
| Final project unlisted video URL and finished submission | MANUAL VERIFICATION REQUIRED | [`README.md`, `Final_Project_Demo`](README.md#final_project_demo) | Author provided [final presentation recording](https://youtu.be/M-JKOfRO1pM); the link and [capstone slides](docs/capstone-slides.html) are in the README. | Verify both links signed out, check video duration and audio, then submit the Track 2 branch to Blackboard. |
