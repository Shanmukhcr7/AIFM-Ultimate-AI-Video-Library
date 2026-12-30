# TT-098: The Open-Air Alpine Cable Car Ascent Over Emerald Valley

Category: Travel and Tourism Cinematics
Subcategory: Rail & Scenic Journeys
Concept ID: TT-098
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Summer mountain travelers aged 22–60
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

From the open-air upper deck of a sleek Swiss cable car (`@PRODUCT_REFERENCE`), the camera glides steadily upward past sheer pine cliffs overlooking emerald valley meadows (`@LOCATION_REFERENCE`).

## Visual Hook

Riding open-air atop an ascending alpine cable car—watching emerald pine valleys drop away beneath snow-dusted peaks.

## Creative Objective

Sell exhilarating open-air panoramic mountain ascent.

## Why This Concept Works

Open-top cable car POVs convey pure altitude and crisp alpine freedom.

## Required References

- `@PRODUCT_REFERENCE` (required): Sleek open-deck double-decker alpine cable car (`@PRODUCT_REFERENCE`) ascending smoothly past sheer pine cliffs and snowy peaks
- `@LOCATION_REFERENCE` (required): Sunlit Swiss alpine valley (`@LOCATION_REFERENCE`) stretching far below suspended steel cables
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Swiss alpine valley (`@LOCATION_REFERENCE`) stretching far below suspended steel cables)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek open-deck double-decker alpine cable car (`@PRODUCT_REFERENCE`) ascending smoothly past sheer pine cliffs and snowy peaks)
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
0–4s: Smooth 24mm ascending POV gripping sleek brushed handrail of `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, emerald valley shrinks gently below while jagged snowy summits rise cleanly ahead.

## Main Production Prompt

### A. Video Objective
Sell exhilarating open-air panoramic mountain ascent.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Sleek open-deck double-decker alpine cable car (`@PRODUCT_REFERENCE`) ascending smoothly past sheer pine cliffs and snowy peaks.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Swiss alpine valley (`@LOCATION_REFERENCE`) stretching far below suspended steel cables. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide smooth stabilized POV from open upper deck rail, 24fps.

### F. Lighting
Bright crisp 5200K alpine mountain sunlight illuminating emerald valley and snowy summits.

### G. Motion, Physics & Action Timing
0–4s: Smooth 24mm ascending POV gripping sleek brushed handrail of `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, emerald valley shrinks gently below while jagged snowy summits rise cleanly ahead.

### H. Audio
Soft rhythmic steel cable roller hum and crisp open-air mountain breeze. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid violent seasick sway, crowded selfie sticks blocking view, garbled signs, or flickering peaks.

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

- Inspired by 2026 Swiss CabriO open-air cable car Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
