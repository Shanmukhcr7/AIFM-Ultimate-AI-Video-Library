# CE-068: Midnight Microwave Stopping Door at 00:01 Like Bomb

Category: Comedy and Entertainment
Subcategory: Relatable Everyday Comedy
Concept ID: CE-068
Duration: 8 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Roommates, parents, late-night snackers
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Dramatize the universal midnight 00:01 microwave-door stop ritual.

## Visual Hook

Opening the microwave door at 00:01 like defusing a nuclear warhead so the beep doesn't wake the house.

## Creative Objective

Teach intense close countdown tension releasing in triumphant silent sigh.

## Why This Concept Works

Stopping the microwave at 00:01 is an unspoken human bond across every household.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A tense 25-year-old roommate crouching eye-level before glowing microwave keypad sweating like a bomb-squad tech.
- `@PRODUCT_REFERENCE` (required): Glowing green digital microwave timer counting '00:03... 00:02... 00:01'.
- `@LOCATION_REFERENCE` (required): Dark quiet midnight apartment kitchen.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A tense 25-year-old roommate crouching eye-level before glowing microwave keypad sweating like a bomb-squad tech.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark quiet midnight apartment kitchen.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Glowing green digital microwave timer counting '00:03... 00:02... 00:01'.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
Sweating snack-hunter hovers trembling thumb millimeters over microwave door release button.

Scene 2 (4–8s):
Duration: 4 seconds.
Timer hits '00:01'; thumb pops door silently open in split-second save — zero beep!

## Main Production Prompt

### A. Video Objective
Teach intense close countdown tension releasing in triumphant silent sigh.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A tense 25-year-old roommate crouching eye-level before glowing microwave keypad sweating like a bomb-squad tech.. Glowing green digital microwave timer counting '00:03... 00:02... 00:01'..

### D. Environment, Physical Geography & Prop Continuity
Dark quiet midnight apartment kitchen.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 85mm thriller push-in alternating between glowing green '00:02' and tense thumb on latch.

### F. Lighting
Dim midnight kitchen lit sharply by green digital clock and warm spinning microwave light.

### G. Motion, Physics & Action Timing
Sweating snack-hunter hovers trembling thumb millimeters over microwave door release button. Timer hits '00:01'; thumb pops door silently open in split-second save — zero beep!

### H. Audio
Loud bomb-tick suspense stopping dead on soft *click* latch + relieved quiet fist-pump.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
exploding microwave fire, garbled giant numbers, extra fingers, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

## How to Generate

1. Generate or stage `@LOCATION_REFERENCE` first using [location-sheet.md](prompts/location/location-sheet.md) with zero people or hero clutter.
2. Generate `@PRODUCT_REFERENCE` / talent sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
3. Run [scene-01.md](prompts/scenes/scene-01.md) using Image-to-Video / Reference-to-Video.
4. Export the crisp last frame of Scene 1 as `@PREVIOUS_SCENE_LAST_FRAME` and run [scene-02.md](prompts/scenes/scene-02.md).
5. Always obtain explicit written consent before using any real person's likeness or cloned voice (`@PERSON_REFERENCE` / `@VOICE_REFERENCE`).

## Prompt Engineering Breakdown

- **Reference Separation:** Locking `@LOCATION_REFERENCE` independently from `@PRODUCT_REFERENCE` prevents set geometry from warping when camera movement begins.
- **Last-Frame Chaining:** `@PREVIOUS_SCENE_LAST_FRAME` eliminates jarring exposure jumps between Scene 1 and Scene 2.
- **Raw Audio Discipline:** Explicit foley and ambient room tone prevent synthetic stock-music hallucinations.

## Common Mistakes

- Overcrowding the first prompt with multiple camera moves at once.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` when transitioning to Scene 2, causing lighting or prop drift.
- Leaving negative constraints generic instead of targeting category-specific failure modes.

## Improvement Tips

- If motion feels rushed, trim secondary background action and emphasize 24fps 180-degree shutter smoothness.
- If texture softens on the hero subject, tighten the lens focal length description and anchor with a cleaner keyframe still.

## Research References

- Inspired by Inspired by viral 00:01 microwave bomb-defusal reels on TikTok (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
