# RS-042: Sunset Beach Footprints Wash

Category: Romantic Storytelling
Subcategory: Coastal Drama
Concept ID: RS-042
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Travel romance creators, meditative storytellers
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking barefoot at water's edge while gentle foamy tide washes smoothly over twin footprints.

## Visual Hook

Glassy wet sand mirrors peach sunset sky as two sets of footprints trail behind linked silhouettes.

## Creative Objective

Teach mirror-wet sand reflection accuracy and calm receding wave foam motion.

## Why This Concept Works

Mirror-sand reflections create effortless serene beauty in 10-second loops.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Barefoot couple walking hand-in-hand away along wet shoreline (@PERSON_REFERENCE) in soft sunset breeze.
- `@PRODUCT_REFERENCE` (required): Rolled-up linen trousers and fluttering sheer hem catching warm sea foam.
- `@LOCATION_REFERENCE` (required): Wide mirror-wet sandy beach reflecting blazing peach and violet sunset clouds.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Barefoot couple walking hand-in-hand away along wet shoreline (@PERSON_REFERENCE) in soft sunset breeze.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Wide mirror-wet sandy beach reflecting blazing peach and violet sunset clouds.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Rolled-up linen trousers and fluttering sheer hem catching warm sea foam.)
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
Bare feet step lightly onto mirror-smooth wet sand reflecting glowing sunset clouds.

Scene 2 (5–10s):
Duration: 5 seconds.
Gentle white sea foam glides across their ankles, erasing footprints while they walk closer shoulder-to-shoulder.

## Main Production Prompt

### A. Video Objective
Teach mirror-wet sand reflection accuracy and calm receding wave foam motion.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Barefoot couple walking hand-in-hand away along wet shoreline (@PERSON_REFERENCE) in soft sunset breeze.. Rolled-up linen trousers and fluttering sheer hem catching warm sea foam..

### D. Environment, Physical Geography & Prop Continuity
Wide mirror-wet sandy beach reflecting blazing peach and violet sunset clouds.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm low ankle-height slow follow shot gliding behind walking silhouettes.

### F. Lighting
Soft peach-and-lavender post-sunset sky mirrored cleanly on wet beach sand.

### G. Motion, Physics & Action Timing
Bare feet step lightly onto mirror-smooth wet sand reflecting glowing sunset clouds. Gentle white sea foam glides across their ankles, erasing footprints while they walk closer shoulder-to-shoulder.

### H. Audio
Slow gentle foaming ocean tide, distant soft seabird, quiet breeze.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
twisted extra feet, jagged choppy wave glitch, muddy brown sky, watermark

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

- Inspired by Inspired by mirror-sand sunset couple reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
