# MH-010: Ancient Cave Painter Grinding Lapis Pigment by Lamp

Category: Mythology and Historical Cinematics
Subcategory: Ancient Indian Art History
Concept ID: MH-010
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Art history, Indian heritage & cinema fans
Recommended Platform: Instagram Reels, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Bring 1,500-year-old Ajanta cave mural mastery vividly to life.

## Visual Hook

Flickering earthen oil lamps revealing glowing ultramarine and ochre murals blossoming across raw basalt stone.

## Creative Objective

Teach warm flickering oil-lamp glow reflecting off vibrant mineral lapis blues.

## Why This Concept Works

Showing the actual artist grinding lapis in lamplight humanizes ancient museum art.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A serene 5th-century Gupta-era monk painter in saffron-ochre robe grinding vibrant blue lapis lazuli pigment on stone.
- `@PRODUCT_REFERENCE` (required): Rich ultramarine mineral pigment bowl, fine bamboo brush, and warm brass oil diya.
- `@LOCATION_REFERENCE` (required): Dim carved basalt Ajanta-style cave monastery lit by flickering earthen lamps.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A serene 5th-century Gupta-era monk painter in saffron-ochre robe grinding vibrant blue lapis lazuli pigment on stone.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dim carved basalt Ajanta-style cave monastery lit by flickering earthen lamps.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Rich ultramarine mineral pigment bowl, fine bamboo brush, and warm brass oil diya.)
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
Monk artisan grinds deep blue lapis lazuli mineral powder smoothly with stone pestle in lamplight.

Scene 2 (7–15s):
Duration: 8 seconds.
Fine brush sweeps delicate graceful curve onto damp lime-plaster cave mural glowing warmly.

## Main Production Prompt

### A. Video Objective
Teach warm flickering oil-lamp glow reflecting off vibrant mineral lapis blues.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A serene 5th-century Gupta-era monk painter in saffron-ochre robe grinding vibrant blue lapis lazuli pigment on stone.. Rich ultramarine mineral pigment bowl, fine bamboo brush, and warm brass oil diya..

### D. Environment, Physical Geography & Prop Continuity
Dim carved basalt Ajanta-style cave monastery lit by flickering earthen lamps.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 65mm push-in from vibrant mineral pigment bowl onto delicate brush stroke on plaster wall.

### F. Lighting
Warm 2200K flickering clay diya light warming saffron robes and rich ochre-blue plaster.

### G. Motion, Physics & Action Timing
Monk artisan grinds deep blue lapis lazuli mineral powder smoothly with stone pestle in lamplight. Fine brush sweeps delicate graceful curve onto damp lime-plaster cave mural glowing warmly.

### H. Audio
Soft rhythmic stone mortar grind, gentle brush stroke on lime plaster, hushed cave silence.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern acrylic tubes, garbled ugly faces, extra fingers, watermark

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

- Inspired by Inspired by Ajanta heritage art documentaries on YouTube India (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
