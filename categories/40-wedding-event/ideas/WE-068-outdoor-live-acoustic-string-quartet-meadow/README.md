# WE-068: Outdoor String Quartet Playing Under Blooming Magnolia

Category: Wedding and Event Promotions
Subcategory: Destination & Outdoor Venues
Concept ID: WE-068
Duration: 15 seconds
Difficulty: Beginner
Format: Text-to-Video
Target Audience: Ceremony musicians, luxury garden venues
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Serene ceremony-prelude live music showcase.

## Visual Hook

Four wooden bows glide in sunlit harmony beneath a blooming white magnolia before vows begin.

## Creative Objective

Sync synchronized violin bow strokes with warm afternoon garden light.

## Why This Concept Works

Live ceremony string quartets convert brides seeking timeless elegance.

## Required References

- `@PRODUCT_REFERENCE` (required): Four gleaming spruce violins and cello resting beneath blooming white magnolia tree.
- `@LOCATION_REFERENCE` (required): Sunlit historic botanical garden ceremony lawn.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit historic botanical garden ceremony lawn.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Four gleaming spruce violins and cello resting beneath blooming white magnolia tree.)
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
Synchronized violinists draw wooden bows smoothly across gleaming amber-varnished strings.

Scene 2 (7–15s):
Duration: 8 seconds.
Single white magnolia petal drifts gently past cello scroll toward sunlit ceremony chairs.

## Main Production Prompt

### A. Video Objective
Sync synchronized violin bow strokes with warm afternoon garden light.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Four gleaming spruce violins and cello resting beneath blooming white magnolia tree..

### D. Environment, Physical Geography & Prop Continuity
Sunlit historic botanical garden ceremony lawn.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm graceful semicircular glide circling musicians beneath falling magnolia petals.

### F. Lighting
Warm afternoon sunlight filtering softly through creamy white magnolia blooms.

### G. Motion, Physics & Action Timing
Synchronized violinists draw wooden bows smoothly across gleaming amber-varnished strings. Single white magnolia petal drifts gently past cello scroll toward sunlit ceremony chairs.

### H. Audio
Warm rich live acoustic string quartet harmony, soft garden breeze.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped violin necks, robotic stiff hands, plastic music stands, watermark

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

- Inspired by Inspired by botanical garden ceremony string-quartet reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
