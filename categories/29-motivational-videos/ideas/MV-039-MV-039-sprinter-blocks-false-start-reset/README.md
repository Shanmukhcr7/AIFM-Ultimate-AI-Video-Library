# MV-039: Sprinter Blocks False Start Reset

Category: Motivational Videos
Subcategory: Mental Toughness
Concept ID: MV-039
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Track athletes, performance mindset creators
Recommended Platform: TikTok / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Composure before execution: stepping back, releasing noise, and setting down razor sharp.

## Visual Hook

Shaking loose nervous tension behind the blocks before locking eyes like steel down lane four.

## Creative Objective

Teach controlled pre-race ritual transition from loose movement to absolute stillness.

## Why This Concept Works

Pre-performance reset rituals teach viewers how to calm nerves instantly.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Sprinter (@PERSON_REFERENCE) stepping calmly back behind blocks, shaking tension out, and resetting sharp.
- `@PRODUCT_REFERENCE` (required): Brushed aluminum starting blocks on crisp blue/red stadium lane.
- `@LOCATION_REFERENCE` (required): Quiet sunlit stadium straightaway bathed in crisp afternoon shadows.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Sprinter (@PERSON_REFERENCE) stepping calmly back behind blocks, shaking tension out, and resetting sharp.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit stadium straightaway bathed in crisp afternoon shadows.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Brushed aluminum starting blocks on crisp blue/red stadium lane.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–7s):
Duration: 7 seconds.
Sprinter stands tall behind blocks shaking arms and shoulders loose in quiet focus.

Scene 2 (7–15s):
Duration: 8 seconds.
Steps smoothly into blocks, places fingertips on white line, and locks unwavering gaze down lane.

## Main Production Prompt

### A. Video Objective
Teach controlled pre-race ritual transition from loose movement to absolute stillness.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Sprinter (@PERSON_REFERENCE) stepping calmly back behind blocks, shaking tension out, and resetting sharp.. Brushed aluminum starting blocks on crisp blue/red stadium lane..

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit stadium straightaway bathed in crisp afternoon shadows.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm low straight-down-lane push tightening smoothly onto unwavering eyes.

### F. Lighting
Crisp late-afternoon stadium shadows stretching cleanly across textured track lanes.

### G. Motion, Physics & Action Timing
Sprinter stands tall behind blocks shaking arms and shoulders loose in quiet focus. Steps smoothly into blocks, places fingertips on white line, and locks unwavering gaze down lane.

### H. Audio
Quiet stadium wind hush, crisp spike-tap into aluminum pedals, slow controlled inhale.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
blurry shaking camera seizure, crooked white lane lines, extra fingers on track, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 7s / 8s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by Olympic pre-race composure edits (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
