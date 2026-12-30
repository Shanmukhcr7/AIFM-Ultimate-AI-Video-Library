# SS-046: Virtual Try-On SaaS Boutique Smartphone Mirror

Category: Startup and SaaS Commercials
Subcategory: Retail AI SaaS
Concept ID: SS-046
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video + Reference-to-Video
Target Audience: Fashion e-commerce brands, app founders
Recommended Platform: Instagram Reels, TikTok, LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Show return-reducing AI virtual fit SaaS in an aspirational D2C fashion moment.

## Visual Hook

Tap on phone swapping jacket silhouettes cleanly before ordering the exact-fit olive trench.

## Creative Objective

Sell virtual try-on APIs to online apparel brands.

## Why This Concept Works

Linking digital try-on directly to confident real-world wear addresses return rates visually.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A stylish 27-year-old shopper smiling calmly in natural bedroom daylight while checking a sleek phone preview.
- `@PRODUCT_REFERENCE` (required): Smartphone showing a clean virtual garment drape preview matching a real olive trench coat.
- `@LOCATION_REFERENCE` (required): Warm sunlit minimalist apartment bedroom with linen curtains and full-length brass mirror.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A stylish 27-year-old shopper smiling calmly in natural bedroom daylight while checking a sleek phone preview.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit minimalist apartment bedroom with linen curtains and full-length brass mirror.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Smartphone showing a clean virtual garment drape preview matching a real olive trench coat.)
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
Shopper taps size/fit preview on sleek smartphone in sunlit apartment.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera arcs smoothly to show shopper adjusting the crisp olive trench coat happily in morning light.

## Main Production Prompt

### A. Video Objective
Sell virtual try-on APIs to online apparel brands.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A stylish 27-year-old shopper smiling calmly in natural bedroom daylight while checking a sleek phone preview.. Smartphone showing a clean virtual garment drape preview matching a real olive trench coat..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit minimalist apartment bedroom with linen curtains and full-length brass mirror.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm arc from smartphone screen up to shopper wearing the crisp olive trench in mirror light.

### F. Lighting
Warm morning window light streaming softly across linen and brass mirror frame.

### G. Motion, Physics & Action Timing
Shopper taps size/fit preview on sleek smartphone in sunlit apartment. Camera arcs smoothly to show shopper adjusting the crisp olive trench coat happily in morning light.

### H. Audio
Soft phone tap, crisp fabric rustle, gentle joyful morning atmosphere.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped glitchy floating clothes, distorted mirror reflection, extra fingers, watermark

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

- Inspired by Inspired by fashion-tech AI try-on SaaS demos on Instagram & LinkedIn (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
