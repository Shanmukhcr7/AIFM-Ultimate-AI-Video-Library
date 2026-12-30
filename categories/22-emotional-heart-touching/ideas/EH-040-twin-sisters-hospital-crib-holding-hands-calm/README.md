# EH-040: Newborn Twins Holding Hands Quiet Nursery Calm

Category: Emotional and Heart-Touching Stories
Subcategory: Pure Tenderness
Concept ID: EH-040
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Families, parents, general audiences
Recommended Platform: Instagram Reels, TikTok, Facebook
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture pure wordless comfort and lifelong bond from day one.

## Visual Hook

Tiny newborn fingers curling instinctively around a twin sibling's hand in peaceful morning sun.

## Creative Objective

Teach delicate soft skin-tone warmth and gentle breathing stillness.

## Why This Concept Works

Peaceful newborn sibling connection brings instant soft smiles.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Two tiny peacefully sleeping newborn twins swaddled in soft cream cotton reaching tiny fingers together.
- `@PRODUCT_REFERENCE` (required): Soft organic cream cotton swaddle blankets inside warm sunlit bassinet.
- `@LOCATION_REFERENCE` (required): Serene warm morning home nursery.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Two tiny peacefully sleeping newborn twins swaddled in soft cream cotton reaching tiny fingers together.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Serene warm morning home nursery.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Soft organic cream cotton swaddle blankets inside warm sunlit bassinet.)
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
Two swaddled newborns rest peacefully side by side in soft cream cotton.

Scene 2 (5–10s):
Duration: 5 seconds.
Tiny hand drifts gently sideways until miniature fingers curl securely around sibling's palm.

## Main Production Prompt

### A. Video Objective
Teach delicate soft skin-tone warmth and gentle breathing stillness.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two tiny peacefully sleeping newborn twins swaddled in soft cream cotton reaching tiny fingers together.. Soft organic cream cotton swaddle blankets inside warm sunlit bassinet..

### D. Environment, Physical Geography & Prop Continuity
Serene warm morning home nursery.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 85mm overhead-oblique push-in on tiny clasping hands.

### F. Lighting
Soft diffused golden morning nursery window light.

### G. Motion, Physics & Action Timing
Two swaddled newborns rest peacefully side by side in soft cream cotton. Tiny hand drifts gently sideways until miniature fingers curl securely around sibling's palm.

### H. Audio
Deep quiet peaceful morning nursery silence, faint birdsong outside.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
distorted baby anatomy, creepy adult eyes, extra fingers, watermark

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

- Inspired by Inspired by tender newborn sibling reels on Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
