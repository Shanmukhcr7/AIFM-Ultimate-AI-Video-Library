# FS-086: Autonomous Eco-Drones Reforesting Scarred Valley

Category: Fantasy and Science Fiction
Subcategory: Ecological Near-Future
Concept ID: FS-086
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Climate-tech, sci-fi & hopeful futurism fans
Recommended Platform: YouTube, LinkedIn, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Showcase near-future ecological restoration sci-fi grounded in real seed-drone tech.

## Visual Hook

Synchronized white reforestation drones planting thousands of emerald seed pods across misty ash slopes at dawn.

## Creative Objective

Teach clean aerial seed-pod deployment and hopeful morning mist sunbeams.

## Why This Concept Works

Near-future tech healing scarred forests feels inspiring and believable.

## Required References

- `@PRODUCT_REFERENCE` (required): Sleek matte-white seed-planting drones firing biodegradable emerald seed pods into charred soil.
- `@LOCATION_REFERENCE` (required): Misty morning wildfire-scarred mountain slope sprouting fresh green shoots.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty morning wildfire-scarred mountain slope sprouting fresh green shoots.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-white seed-planting drones firing biodegradable emerald seed pods into charred soil.)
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
Fleet of sleek white seed-planting drones glides steadily above charred misty forest valley.

Scene 2 (7–15s):
Duration: 8 seconds.
Pods drop cleanly into damp ash soil as golden dawn sunbeams illuminate fresh green saplings.

## Main Production Prompt

### A. Video Objective
Teach clean aerial seed-pod deployment and hopeful morning mist sunbeams.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Sleek matte-white seed-planting drones firing biodegradable emerald seed pods into charred soil..

### D. Environment, Physical Geography & Prop Continuity
Misty morning wildfire-scarred mountain slope sprouting fresh green shoots.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 24mm aerial drone glide sweeping past sleek white eco-drones over misty hillside.

### F. Lighting
Warm hopeful sunrise sunbeams breaking through morning mountain mist onto fresh green sprouts.

### G. Motion, Physics & Action Timing
Fleet of sleek white seed-planting drones glides steadily above charred misty forest valley. Pods drop cleanly into damp ash soil as golden dawn sunbeams illuminate fresh green saplings.

### H. Audio
Soft clean electric drone hum, crisp pneumatic seed-pod *THWUP*, joyful morning birdsong.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warfare killer bombs, smoky burning fire, distorted drones, watermark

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

- Inspired by Inspired by Solarpunk reforestation drone concept films (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
