# PL-078: Local Florist E-Bike Morning Bouquet Delivery

Category: Professional Lifestyle Videos
Subcategory: Consultants, Travel & Business Mobility
Concept ID: PL-078
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Small-business founders, sustainable local couriers
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Joyful eco-friendly small-business morning delivery.

## Visual Hook

Zero delivery vans—pedaling fresh morning market blooms straight to neighborhood doorsteps.

## Creative Objective

Deliver vibrant pastel flowers bouncing gently in sunlight on smooth e-bike ride.

## Why This Concept Works

Cargo-bike flower deliveries radiate pure morning neighborhood charm.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE courier in canvas apron pedaling cargo e-bike filled with fresh flowers.
- `@PRODUCT_REFERENCE` (required): Wooden front cargo box overflowing with kraft-wrapped pastel morning bouquets.
- `@LOCATION_REFERENCE` (required): Sunlit quiet neighborhood cobblestone street at 8 AM.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE courier in canvas apron pedaling cargo e-bike filled with fresh flowers.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit quiet neighborhood cobblestone street at 8 AM.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wooden front cargo box overflowing with kraft-wrapped pastel morning bouquets.)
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
Cargo e-bike front crate overflows cheerfully with kraft-wrapped daisies and roses.

Scene 2 (7–15s):
Duration: 8 seconds.
@PERSON_REFERENCE rings brass bell cheerfully pulling up outside sunlit brick storefront.

## Main Production Prompt

### A. Video Objective
Deliver vibrant pastel flowers bouncing gently in sunlight on smooth e-bike ride.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE courier in canvas apron pedaling cargo e-bike filled with fresh flowers.. Wooden front cargo box overflowing with kraft-wrapped pastel morning bouquets..

### D. Environment, Physical Geography & Prop Continuity
Sunlit quiet neighborhood cobblestone street at 8 AM.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm upbeat parallel glide alongside flower-filled cargo e-bike.

### F. Lighting
Warm golden 8 AM morning sunlight illuminating fresh blooms.

### G. Motion, Physics & Action Timing
Cargo e-bike front crate overflows cheerfully with kraft-wrapped daisies and roses. @PERSON_REFERENCE rings brass bell cheerfully pulling up outside sunlit brick storefront.

### H. Audio
Cheerful brass bicycle bell *DING-DING!*, crisp tire hum, morning birdsong.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
smashed wilted petals, traffic crash, extra limbs, watermark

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

- Inspired by Inspired by cargo-bike urban florist delivery Reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
