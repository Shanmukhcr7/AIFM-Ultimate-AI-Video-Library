# ES-052: Silvopasture Orchards Keeping Cattle Cool Naturally

Category: Environment and Sustainability
Subcategory: Reforestation & Urban Canopy
Concept ID: ES-052
Duration: 15 seconds
Difficulty: Beginner
Format: Text-to-Video
Target Audience: Regenerative ranchers, climate educators
Recommended Platform: YouTube Shorts / Facebook
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Peaceful pastoral portrait of silvopasture agroforestry.

## Visual Hook

Planting wide rows of nut trees right inside pastures cools cattle and locks carbon deep in roots.

## Creative Objective

Show ranchers how trees boost pasture resilience and shade.

## Why This Concept Works

Idyllic tree-lined pastures communicate regenerative agriculture effortlessly.

## Required References

- `@PRODUCT_REFERENCE` (required): Spaced rows of mature chestnut and locust trees shading lush pasture cattle.
- `@LOCATION_REFERENCE` (required): Rolling green summer hillside bathed in warm afternoon sunlight.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rolling green summer hillside bathed in warm afternoon sunlight.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Spaced rows of mature chestnut and locust trees shading lush pasture cattle.)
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
Camera glides down airy orchard alley planted cleanly across lush green hillside pasture.

Scene 2 (7–15s):
Duration: 8 seconds.
Cattle rest contentedly in cool dappled tree shade chewing fresh grass peacefully.

## Main Production Prompt

### A. Video Objective
Show ranchers how trees boost pasture resilience and shade.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Spaced rows of mature chestnut and locust trees shading lush pasture cattle..

### D. Environment, Physical Geography & Prop Continuity
Rolling green summer hillside bathed in warm afternoon sunlight.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm smooth drone glide skimming cleanly between sunlit tree rows over resting cattle.

### F. Lighting
Warm golden afternoon sun filtering softly through leafy chestnut canopies.

### G. Motion, Physics & Action Timing
Camera glides down airy orchard alley planted cleanly across lush green hillside pasture. Cattle rest contentedly in cool dappled tree shade chewing fresh grass peacefully.

### H. Audio
Soft breeze through chestnut leaves, gentle cow bell, distant meadowlark.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
overgrazed mud pit, dead leafless sticks, warped animal legs, watermark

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

- Inspired by Inspired by Savanna Institute silvopasture farm showcases (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
