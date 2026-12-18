# Neon Defender — Final Python Capstone Presentation

**Project:** Neon Defender · Track 2 — Custom Game Assets · Xavier Chitison

## Final submission links

- **[Watch the recorded final presentation](https://youtu.be/M-JKOfRO1pM)**
- **[View the interactive capstone slide deck](https://htmlpreview.github.io/?https://github.com/XavierChitison/alien_Invasion_starter/blob/track_2_assets/docs/capstone-slides.html)**
- **[Open the source slides](docs/capstone-slides.html)**
- **[Track 2 GitHub branch to submit in Blackboard](https://github.com/XavierChitison/alien_Invasion_starter/tree/track_2_assets)**

The author supplied the new video URL. **A working signed-out video link, audio quality, and recording duration must be verified manually.**

## Required five-minute capstone format

| Time | Segment | What the presentation should cover |
| --- | --- | --- |
| 0:00–0:15 | Slide 1 — Introduction | Name, game title, custom assets track, development studio. |
| 0:15–2:00 | Slide 2 — Live gameplay | Main menu, Play, controls, custom neon assets, scoring, waves, stable game loop. |
| 2:00–2:52 | Slide 3 — What went right | `Ship` and `Alien` inherit from `pygame.sprite.Sprite`; separate `AlienFleet`, `GameAudio`, and `Interface`. |
| 2:52–3:46 | Slide 4 — What to improve | `AlienInvasion` has many responsibilities; separate input/collision logic. Separate high-score JSON persistence from `GameStats`. |
| 3:46–4:30 | Slide 5 — Risk and changes | New assets and audio introduce compatibility risk; explain milestone commits, tests, and documentation. |
| 4:30–5:00 | Slide 6 — Advice | Keep classes focused; use small commits and regression tests. |
| Appendix only | Slide 7 — Submission | Do not narrate as part of five-minute delivery. |

The professor requires **a slideshow for the architectural postmortem**, **approximately 2 minutes of gameplay**, and **approximately 3 minutes of code/design analysis**. The permitted time range is 3–7 minutes, but aim for five minutes.

## Final submission verification

1. Open both the video and slides in an incognito/private browser window. Ensure the video is **Unlisted** or **Public**, not Private.
2. Play the video and confirm narration is clearly audible, game footage runs, and the postmortem slides appear.
3. Confirm the recorded video includes two design successes, two structural improvements, one technical risk/workflow reflection, and two pieces of advice.
4. Confirm [README.md](README.md) includes both live links.
5. Submit only the **Track 2 branch URL** to Blackboard.

---

## Archived earlier gameplay-only walkthrough (not the capstone format)

The material below was written for an earlier near-five-minute **gameplay walkthrough**. Its times are **not** the required two-part final capstone format above. Keep it only as a recording and game feature reference.

The final video should run about **4 minutes 55 seconds**, with room to hear the sound effects and music. Rehearse the narration once and keep the exported video under five minutes. No earlier instructor feedback was available in the materials reviewed. Describe the fixes you can show in the game and history.

## Before recording

- Launch the game from `track_2_assets` and leave it on the main menu. Open `alien_invasion.py`, `game_stats.py`, `alien_fleet.py`, and `audio.py` in your editor. Open the [Track 2 branch and commit history](https://github.com/XavierChitison/alien_Invasion_starter/commits/track_2_assets) in a browser tab.
- Record an extra gameplay clip of the fleet dropping at the edge and another of a real wave clear if you can get one. If you do not get a wave clear, explain it while pointing at the level field and show the code later.
- Record all three life losses in a separate take. Let the fleet advance between losses, then trim this waiting time. Keep the last impact or bottom breach, the transition to game over, and the first few seconds of endgame music together in one clip. Use the following times as positions in the edited video.

## Timed walkthrough and speaking script

### 0:00–0:25 · Introduce the project

**Show** the title menu with the full window caption visible. Let the stars move for a moment.

> Hi, I’m Xavier Chitison. This is Neon Defender, my Track 2 Pygame project. Track 2 is about custom game assets. I kept the Alien Invasion gameplay and gave it a neon arcade theme, with a cyan ship, magenta invaders, glowing lasers, and original sound.

### 0:25–0:55 · Tour the menu

**Show** the artwork, high score, controls, and mouse hover on Play and Exit. Click **Play** near the end. Leave a pause for the click and the start of the music.

> This is the first screen. The ship artwork comes from the same sprite I use in the game. The stars move behind it, and the menu shows the record and the controls. The interface tries Trebuchet MS, Verdana, and Arial before using Pygame’s fallback font. The buttons light up when I hover. Listen for the short click as I select Play.

### 0:55–1:35 · Show the player assets and controls

**Show** the dark starfield, cyan ship, and a few laser shots. Hold a movement key briefly and let the ship reach an edge. Pause narration while the music and laser play.

> The ship moves with A and D or the arrow keys. Space fires this glowing cyan laser. A shot has its own sound, and that sound plays only when the game creates a projectile. Here’s the movement boundary. The ship stops at the edge. The music you hear now loops while the game is in play.

### 1:35–2:15 · Show the fleet and explosions

**Show** the wedge, a direction change, and a hit with its shockwave and sound. Pause over the impact so the sound is audible.

> The fleet has twenty-five aliens. I build centered rows of nine, seven, five, three, and one. The wings alternate between two images while the fleet moves. At an edge the whole fleet drops and changes direction. Here’s a hit. The alien disappears, a neon ring expands behind the remaining fleet, and the explosion sound plays.

### 2:15–2:45 · Read the HUD

**Show** the dashboard and a score change. Include your wave-clear clip if available, then show a loss removing one custom ship icon.

> The dashboard shows my current score, all-time record, level, and lives. Every alien is worth a hundred points. Clearing the entire fleet advances the level and increases the speeds for the next wedge. A ship collision or a bottom breach costs one life. The wedge resets after a nonfatal loss, and the music keeps playing.

### 2:45–3:30 · Show the final loss and game over

**Show** the last-life clip. Leave several seconds of endgame music audible. Point at the three buttons and the results. Mention the record indicator even if this run does not beat the saved record.

> This is the last life. You can see the ship and fleet freeze when the overlay opens. The game-over music is a separate loop. The panel shows my final score, the record, and the level I reached. A record-breaking run also gets a New High Score message. I can replay, go back to the main menu, or quit. Returning to the menu keeps the endgame music playing until I start a new run.

### 3:30–4:00 · Replay

**Click** **Play Again**. Let the click and change of music come through, then point at level 1, the new wedge, and three ship icons.

> Play Again uses the same fresh-start routine as the first Play. I’m back to zero points, level one, and three lives. The projectiles and explosion effects are cleared, and I get the opening fleet and starting speeds. The endgame track has switched back to the faster gameplay loop.

### 4:00–4:40 · Explain the code

**Show** `game_stats.py` at `GameState`, `alien_invasion.py` at `AlienInvasion.run_game()` and `_check_collisions()`, and `audio.py` at the music-switching methods. Enlarge the editor text before recording.

> `GameStats` keeps one set of counters and holds the current `GameState`. In `AlienInvasion.run_game()`, the game checks input and draws every frame. Movement and collisions run only while the state is Playing. `_check_collisions()` gets one position per destroyed alien, which gives me the points and the position for each burst. `GameAudio` uses a single music stream, so switching tracks replaces the previous loop.

### 4:40–4:55 · Show the branch and close

**Show** the Track 2 commit history and point out the November milestone work and the final commits.

> The final work is on `track_2_assets`. You can see the earlier ship and wedge commits in November. I connected the existing GameStats, Button, and HUD to the game loop, then used the same Play routine for replays so every round resets correctly. Thanks for watching.

## Record the screen, microphone, and game audio with OBS

1. Make a **Gameplay** scene. On Windows, add **Window Capture** and select **Neon Defender - Track 2**. Capture game sound through the window source's audio capture option if available, or use **Desktop Audio** and silence unrelated apps. On macOS, add **macOS Screen Capture** and select the game window. OBS can capture that audio on macOS 13 and later. On earlier macOS versions, follow OBS's audio-routing guide or use a newer system for the recording. Make a second scene for your editor and browser, or use a clean display capture and switch windows as you narrate. [OBS sources](https://obsproject.com/kb/Sources-Guide) · [Windows application audio](https://obsproject.com/kb/application-audio-capture-guide/) · [macOS desktop audio](https://obsproject.com/kb/macos-desktop-audio-capture-guide)
2. Select your microphone under **Settings → Audio** or add one **Audio Input Capture** source. On macOS, grant OBS screen recording and microphone permissions when prompted. Use one capture source per signal to avoid an echo. Fit the window to the preview and confirm the controls and HUD are readable. [OBS quick start](https://obsproject.com/kb/quick-start-guide) · [macOS permissions](https://obsproject.com/kb/macos-permissions-guide/)
3. Say a sentence while shooting a laser and check that the mic and game show separate activity in the **Audio Mixer**. Keep the game below your voice and give each sound a short gap in your narration. Make a ten-second test recording, play it back, and adjust before the full take. [OBS quick start](https://obsproject.com/kb/quick-start-guide)
4. Choose a recording folder in **Settings → Output**. Record in MKV, then use **File → Remux Recordings** to produce an MP4. Edit out waiting time, then watch the export to check the duration, legibility, clip order, and both audio sources. [OBS recording output guide](https://obsproject.com/kb/standard-recording-output-guide)

## Upload as Unlisted

1. In YouTube Studio, select **Create → Upload videos** and choose the finished file. Title it **Neon Defender — Track 2 Final Project Demo**. Complete the details, then set **Visibility → Unlisted** and save. [YouTube upload instructions](https://support.google.com/youtube/answer/57407) · [YouTube visibility settings](https://support.google.com/youtube/answer/157177)
2. Open the video URL in a signed-out browser window. Play enough of the recording to confirm the game, voice, and sound are available to a viewer with the link.
3. Put that actual URL under `Final_Project_Demo` in [`README.md`](README.md). Add the actual unlisted links for Milestones 1 and 2 under their separate headings when available.
