# RE-017: The Modern Limestone & Cedar Residence Dusk Driveway Glide

Category: Real Estate and Architecture Videos
Subcategory: Modern Luxury Villas
Concept ID: RE-017
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Residential homebuyers and realtors aged 28–65
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At blue-hour dusk along a landscaped motor court (`@LOCATION_REFERENCE`), the camera glides steadily toward a glowing two-story limestone and cedar home (`@PRODUCT_REFERENCE`).

## Visual Hook

Soft warm bollard lights guide the eye up a manicured motor court toward a glowing limestone-and-cedar residence at dusk.

## Creative Objective

Showcase strong residential curb appeal and inviting evening warmth.

## Why This Concept Works

Twilight exterior glides consistently outperform daytime front-elevation listing clips.

## Required References

- `@PRODUCT_REFERENCE` (required): Two-story warm limestone and clear-cedar gable residence (`@PRODUCT_REFERENCE`) glowing warmly through black steel windows
- `@LOCATION_REFERENCE` (required): Manicured gravel motor court lined with soft warm landscape bollard lights (`@LOCATION_REFERENCE`) at dusk
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Manicured gravel motor court lined with soft warm landscape bollard lights (`@LOCATION_REFERENCE`) at dusk)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Two-story warm limestone and clear-cedar gable residence (`@PRODUCT_REFERENCE`) glowing warmly through black steel windows)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
0–5s: Smooth 24mm forward glide down manicured path lined with low glowing landscape lights.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm glowing limestone gable and black steel windows fill frame cleanly.

## Main Production Prompt

### A. Video Objective
Showcase strong residential curb appeal and inviting evening warmth.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two-story warm limestone and clear-cedar gable residence (`@PRODUCT_REFERENCE`) glowing warmly through black steel windows.

### D. Environment, Physical Geography & Prop Continuity
Manicured gravel motor court lined with soft warm landscape bollard lights (`@LOCATION_REFERENCE`) at dusk. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide gimbal glide approaching centered front elevation, 24fps.

### F. Lighting
Cool 6200K twilight sky balanced with warm 3000K interior windows and path lights.

### G. Motion, Physics & Action Timing
0–5s: Smooth 24mm forward glide down manicured path lined with low glowing landscape lights. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm glowing limestone gable and black steel windows fill frame cleanly.

### H. Audio
Hushed tranquil suburban twilight stillness. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid cluttered trash bins, parked messy cars, harsh blue security floodlights, or flickering windows.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 5s / 5s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by 2026 twilight luxury residential curb appeal Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
