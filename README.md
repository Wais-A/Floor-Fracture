# Floor Fracture

A mixed-reality survival game for Meta Quest 3. Glass panes are fitted to your real, scanned floor. When a pane cracks, step onto a safe one before the countdown reaches zero, or fall through into one of six chambers 80 m below.

**Demo video:** [Watch on Google Drive](https://drive.google.com/file/d/1KkyiITmPdHQmwuXf5sJBeYE2vknu9BD5/view?usp=sharing)

## Features

- **Fits your real room.** The glass board is fitted to your scanned floor, around furniture. Passthrough keeps your room visible, and Meta's Depth API lets real objects appear in front of the glass.
- **Step to survive.** Amber cracks and a crackling sound mark the panes about to break. A ring underfoot shows which pane is holding you up.
- **Rising difficulty.** Later levels add fog, sliding and patrolling panes, sweeping spotlights, lightning and jumps across gaps.
- **Six fall endings:** Water, Lava, Tar Pit, Space, Sand and Snow, each with its own sound.
- **Hands or controllers.** Press menu buttons with a fingertip, point and pinch, or use the controller ray and trigger. Controllers give a haptic buzz on menu buttons and rumble during falls.
- **Comfort and settings.** Reduced-motion falls, warning intensity, volume, and an optional narrator, with a preview pane for the warning style. Works standing, and the menu is reachable when seated.
- **Saved progress.** Level select for every level you have reached, and Retry on the level you lost.

| Just before the glass breaks | Looking back up during a fall |
|---|---|
| ![The ring, timer and cracked glass on the brick arena](./Docs/Media/floor-entry-classic.png) | ![Surviving glass panes and the brick floor above the player's opening](./Docs/Media/floor-entry-overhead.png) |

## Requirements

- **Hardware:** Meta Quest 3 with hand tracking or Touch controllers, a clear patch of floor with a saved Space Setup scan, and a USB-C cable for installing.
- **Software:** Unity `6000.6.10f1` with Android Build Support (SDK, NDK, OpenJDK), Git with Git LFS, and Android Platform Tools (`adb`).

## Build

1. Clone with Git LFS enabled and run `git lfs pull`.
2. Open the project folder in Unity Hub with Unity `6000.6.10f1`. Packages resolve from the lockfile.
3. In **File → Build Profiles**, select the **Meta Quest** profile and choose **Build**. The APK is written to `Builds/Quest/FloorFracture.apk`.

## Install

1. Enable developer mode on the Quest and allow USB debugging when prompted.
2. Connect the headset and run `adb install -r Builds/Quest/FloorFracture.apk`.
3. Open Floor Fracture from **Unknown Sources** in the Quest library and allow spatial data.

## Known issues

- I have occasionally lost on a pane that should have been safe, and furniture edges can flicker against the brick while turning.
- Outside testers enjoyed the game, but some found the full-motion falls intense enough to feel dizzy. **Reduced motion** in Settings softens the fall, and a held pinch or A/X skips it.
- In OVR Metrics Tool the game runs at about 73 FPS on the tiles and about 72 FPS after landing, but dips to about 68 FPS during a fall, below the 72 FPS target.
- The first large shatter on a 64-pane board can take longer than the 13.9 ms frame budget, causing a brief hitch.
- An early commit (`3265e4b`) contains a local Meta editor pairing credential. Current source and builds do not include it.

## Future development

- **Comfort on first launch.** Offer Reduced motion before the first wave, so players prone to dizziness start with gentler falls.
- **Meta Horizon Store release.** I have been encouraged to publish the game. That needs a release build, store art, a privacy policy covering spatial data, and Meta's Virtual Reality Checks (VRCs).
- **Smoother falls and shatters,** holding 72 FPS through the fall and keeping every frame under the 13.9 ms budget.
- **More levels and hazards,** with an online leaderboard.
- **Pass-and-play mode,** so friends in the same room can take turns on one board.

## Credits

Wais Almakaleh is the solo developer. Unity provides the engine and URP. Meta provides the Quest runtime, Meta XR SDK, MRUK and the licensed Floor Zone sample. Every asset's creator and license is listed in [Asset credits](<./Docs/Asset credits.md>).

## AI usage

I used AI assistants as pair programmers. I made the design decisions, tested every change on the Quest 3, and decided what to keep:

- **OpenAI Codex:** I used it to compare SDKs, troubleshoot, draft design documentation, implement features and run automated checks.
- **Claude Code (Anthropic):** I used it to plan features in plan mode, write and debug Unity C# scripts, drive the Unity Editor and the Meta XR Simulator for checks, investigate Quest performance with Meta's `metavr` tools, and update the README and documentation.
