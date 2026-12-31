# WE-041: Couple Laughing On Sunlit Vintage Yellow Lisbon Tram

Category: Wedding and Event Promotions
Subcategory: Pre-Wedding & Engagement Cinematics
Concept ID: WE-041
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Destination engagement photographers, travel couples
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Effortless European city engagement reel.

## Visual Hook

Sunlit azulejo tiles, a classic yellow tram, and spontaneous laughter climbing Lisbon's hills.

## Creative Objective

Keep vintage tram movement smooth while preserving couple's candid connection.

## Why This Concept Works

Iconic yellow trams and cobblestone hills remain top European engagement backdrops.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE in cream linen blazer leaning playfully beside vintage yellow tram window.
- `@PRODUCT_REFERENCE` (required): Classic sunlit yellow-and-white wooden Lisbon streetcar gliding up cobbled hill.
- `@LOCATION_REFERENCE` (required): Tile-walled Alfama cobblestone street glowing in warm afternoon light.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE in cream linen blazer leaning playfully beside vintage yellow tram window.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Tile-walled Alfama cobblestone street glowing in warm afternoon light.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic sunlit yellow-and-white wooden Lisbon streetcar gliding up cobbled hill.)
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
Classic yellow wooden tram rings brass bell gliding up narrow azulejo-tiled hill.

Scene 2 (7–15s):
Duration: 8 seconds.
@PERSON_REFERENCE and partner lean near open wooden window laughing joyfully in breeze.

## Main Production Prompt

### A. Video Objective
Keep vintage tram movement smooth while preserving couple's candid connection.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE in cream linen blazer leaning playfully beside vintage yellow tram window.. Classic sunlit yellow-and-white wooden Lisbon streetcar gliding up cobbled hill..

### D. Environment, Physical Geography & Prop Continuity
Tile-walled Alfama cobblestone street glowing in warm afternoon light.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm smooth parallel glide matching vintage tram climbing sunlit tiled alley.

### F. Lighting
Warm golden Iberian afternoon sunlight bouncing off pastel facades.

### G. Motion, Physics & Action Timing
Classic yellow wooden tram rings brass bell gliding up narrow azulejo-tiled hill. @PERSON_REFERENCE and partner lean near open wooden window laughing joyfully in breeze.

### H. Audio
Charming vintage tram *CLANG-CLANG* bell, rhythmic steel rail clack, warm laughter.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern crowded tourist bus, warped tram tracks, extra limbs, watermark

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

- Inspired by Inspired by Lisbon Alfama pre-wedding reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
