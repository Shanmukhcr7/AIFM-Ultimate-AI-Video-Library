# IS-053: Spiral Marble Staircase Into Clear Ocean

Category: Impossible and Surreal Concepts
Subcategory: Impossible Interiors
Concept ID: IS-053
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Thalassophobia/wonder creators, surreal architects
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Arresting architectural surrealism inviting viewers to descend beneath clear sunlit water.

## Visual Hook

An ornate white marble spiral staircase descends impossibly straight down beneath crystal ocean waves.

## Creative Objective

Teach clean waterline refraction splitting dry white marble steps above from turquoise steps below.

## Why This Concept Works

Underwater staircases trigger simultaneous wonder and thrilling curiosity.

## Required References

- `@PRODUCT_REFERENCE` (required): Grand white marble spiral staircase descending cleanly straight down into crystal turquoise ocean sea.
- `@LOCATION_REFERENCE` (required): Sunlit open sky horizon above mirror-clear turquoise sea.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit open sky horizon above mirror-clear turquoise sea.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Grand white marble spiral staircase descending cleanly straight down into crystal turquoise ocean sea.)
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
Ornate white marble spiral stairs wind down cleanly out of bright sky toward glassy turquoise sea.

Scene 2 (7–15s):
Duration: 8 seconds.
Steps plunge unbroken beneath crystal surface refracting rippling blue caustics deep downward.

## Main Production Prompt

### A. Video Objective
Teach clean waterline refraction splitting dry white marble steps above from turquoise steps below.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Grand white marble spiral staircase descending cleanly straight down into crystal turquoise ocean sea..

### D. Environment, Physical Geography & Prop Continuity
Sunlit open sky horizon above mirror-clear turquoise sea.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm smooth spiral descent gliding down toward clear turquoise waterline.

### F. Lighting
Bright crisp coastal sun casting rippling turquoise caustics across submerged marble steps.

### G. Motion, Physics & Action Timing
Ornate white marble spiral stairs wind down cleanly out of bright sky toward glassy turquoise sea. Steps plunge unbroken beneath crystal surface refracting rippling blue caustics deep downward.

### H. Audio
Soft coastal breeze blending smoothly into serene muffled underwater caustics hush.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
murky scary shark attack, crumbling broken concrete stairs, muddy gray, watermark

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

- Inspired by Inspired by ocean-staircase surreal architectural Reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
