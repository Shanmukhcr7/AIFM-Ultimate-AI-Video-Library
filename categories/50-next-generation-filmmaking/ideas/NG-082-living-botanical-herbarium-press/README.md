# NG-082: Pressed Herbarium Specimen Revive

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Hybrid Tactile Animation
Concept ID: NG-082
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Botanical brands, perfumers, and natural historians
Recommended Platform: Instagram Reels / Pinterest / Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Connect classical botanical archives with living botanical skincare or fragrance ingredients.

## Visual Hook

Flat dried lavender pressed onto archival paper lifts upward and blooms vivid purple in 3D.

## Creative Objective

Promote natural perfumery, botanical skincare, and museum herbariums.

## Why This Concept Works

Flat-to-3D botanical revival feels gentle, refined, and deeply tactile.

## Required References

- `@PRODUCT_REFERENCE` (required): 2D dried botanical specimen inflating gracefully back into lush 3D living bloom
- `@LOCATION_REFERENCE` (required): Warm sunlit botanist oak desk beside brass magnifying glass and handwritten ink label
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit botanist oak desk beside brass magnifying glass and handwritten ink label)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (2D dried botanical specimen inflating gracefully back into lush 3D living bloom)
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
Pressed dried lavender stem lies flat beneath fine linen tape on cream herbarium sheet.

Scene 2 (7–15s):
Duration: 8 seconds.
Stem arches gently upward off paper, swelling into vibrant fresh morning-dewy purple blooms.

## Main Production Prompt

### A. Video Objective
Promote natural perfumery, botanical skincare, and museum herbariums.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
2D dried botanical specimen inflating gracefully back into lush 3D living bloom.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit botanist oak desk beside brass magnifying glass and handwritten ink label. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
45-degree 85mm macro glide rising gently as petals lift off paper

### F. Lighting
Warm morning window sunbeams grazing crisp archival cotton paper grain

### G. Motion, Physics & Action Timing
Pressed dried lavender stem lies flat beneath fine linen tape on cream herbarium sheet. Stem arches gently upward off paper, swelling into vibrant fresh morning-dewy purple blooms.

### H. Audio
Crisp dry paper rustle, soft dewy botanical swell, gentle morning breeze.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
scrambled gibberish handwritten label, plastic flowers, jarring jump cut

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

- Inspired by Herbarium flat-to-living animations observed on Behance, 2026-04. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
