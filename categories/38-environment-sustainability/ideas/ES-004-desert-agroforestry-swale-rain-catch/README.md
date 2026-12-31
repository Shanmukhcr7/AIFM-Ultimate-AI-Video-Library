# ES-004: Desert Swale Turning Rain Into Green Oasis

Category: Environment and Sustainability
Subcategory: Reforestation & Urban Canopy
Concept ID: ES-004
Duration: 20 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Permaculture educators, climate NGOs
Recommended Platform: YouTube Shorts / Facebook
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Aerial hydrological storytelling of rainwater harvesting in drylands.

## Visual Hook

One monsoon downpour fills a carved desert contour line, waking an entire valley in green.

## Creative Objective

Explain how contour earthworks reverse desertification visually.

## Why This Concept Works

Dry-to-lush landscape transformation is one of the highest-retention climate formats.

## Required References

- `@PRODUCT_REFERENCE` (required): Contoured stone-and-earth rainwater harvesting swale channel across arid red terrain.
- `@LOCATION_REFERENCE` (required): Semi-arid terracotta plateau transitioning into lush green acacia and grass belts.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Semi-arid terracotta plateau transitioning into lush green acacia and grass belts.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Contoured stone-and-earth rainwater harvesting swale channel across arid red terrain.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Monsoon rain sheets fill carved contour trench winding across parched red earth.

Scene 2 (10–20s):
Duration: 10 seconds.
Clouds break; water sinks cleanly as vibrant green grasses and young acacias flourish along banks.

## Main Production Prompt

### A. Video Objective
Explain how contour earthworks reverse desertification visually.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Contoured stone-and-earth rainwater harvesting swale channel across arid red terrain..

### D. Environment, Physical Geography & Prop Continuity
Semi-arid terracotta plateau transitioning into lush green acacia and grass belts.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm smooth high-altitude aerial dolly tracking along curving contour swale.

### F. Lighting
Dramatic slate-blue storm clouds parting into warm golden post-rain sunshine.

### G. Motion, Physics & Action Timing
Monsoon rain sheets fill carved contour trench winding across parched red earth. Clouds break; water sinks cleanly as vibrant green grasses and young acacias flourish along banks.

### H. Audio
Steady rain drumming, trickling water into earth, warm wind over thriving leaves.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
muddy glitching water, sudden teleporting trees, flat 2D texture, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by dryland permaculture restoration documentaries (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
