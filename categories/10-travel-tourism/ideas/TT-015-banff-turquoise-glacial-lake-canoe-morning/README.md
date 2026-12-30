# TT-015: The Glacial Turquoise Lake Red Wooden Canoe Glide

Category: Travel and Tourism Cinematics
Subcategory: Alpine & Mountain Expeditions
Concept ID: TT-015
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: North American road-trippers and outdoor paddlers aged 22–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

From the bow of a crimson wooden canoe (`@PRODUCT_REFERENCE`), the camera glides silently across a mirror-still turquoise glacial lake (`@LOCATION_REFERENCE`) reflecting towering snow-streaked peaks.

## Visual Hook

A classic crimson wooden canoe slices gently through mirror-still turquoise glacial water—reflecting snow-dusted Rockies.

## Creative Objective

Sell serene wilderness paddling and pristine alpine majesty.

## Why This Concept Works

Crimson canoe bows over opaque glacial turquoise water remain timeless outdoor icons.

## Required References

- `@PRODUCT_REFERENCE` (required): Classic cedar-ribbed crimson canoe prow (`@PRODUCT_REFERENCE`) parting mirror-still opaque turquoise glacial lake water
- `@LOCATION_REFERENCE` (required): Towering snow-streaked Canadian Rockies amphitheater (`@LOCATION_REFERENCE`) mirrored in glassy turquoise lake
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Towering snow-streaked Canadian Rockies amphitheater (`@LOCATION_REFERENCE`) mirrored in glassy turquoise lake)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic cedar-ribbed crimson canoe prow (`@PRODUCT_REFERENCE`) parting mirror-still opaque turquoise glacial lake water)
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
0–5s: Smooth 24mm bow POV as crimson `@PRODUCT_REFERENCE` slices clean glassy V-ripples across turquoise mirror.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, towering pine-lined glacial valley reflects sharply across calm surface.

## Main Production Prompt

### A. Video Objective
Sell serene wilderness paddling and pristine alpine majesty.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Classic cedar-ribbed crimson canoe prow (`@PRODUCT_REFERENCE`) parting mirror-still opaque turquoise glacial lake water.

### D. Environment, Physical Geography & Prop Continuity
Towering snow-streaked Canadian Rockies amphitheater (`@LOCATION_REFERENCE`) mirrored in glassy turquoise lake. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide bow-mounted smooth glide across glassy water, 24fps.

### F. Lighting
Crisp 5200K morning mountain sunlight lighting snow peaks and vibrant mineral turquoise.

### G. Motion, Physics & Action Timing
0–5s: Smooth 24mm bow POV as crimson `@PRODUCT_REFERENCE` slices clean glassy V-ripples across turquoise mirror. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, towering pine-lined glacial valley reflects sharply across calm surface.

### H. Audio
Gentle wooden hull ripple and quiet serene alpine lake stillness. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid crowded rental docks, bright orange lifejacket piles, noisy motorboats, or flickering mountains.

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

- Inspired by 2026 Banff glacial turquoise lake canoe Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
