# TT-044: The Moorish Tiled Courtyard & Sunlit Bitter Orange Trees

Category: Travel and Tourism Cinematics
Subcategory: Cultural & Heritage Journeys
Concept ID: TT-044
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Architecture travelers and Andalusia explorers aged 24–60
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a tranquil Andalusian palace courtyard (`@LOCATION_REFERENCE`), the camera glides through an intricate carved stucco arch (`@PRODUCT_REFERENCE`) toward sunlit orange trees and fountain.

## Visual Hook

Intricate carved stucco arches open onto glossy green bitter-orange trees heavy with bright citrus—bathed in warm Seville sun.

## Creative Objective

Showcase fragrant courtyard harmony and Mudéjar geometric craft.

## Why This Concept Works

Bright orange trees seen through intricate Moorish arches evoke warm southern Spain.

## Required References

- `@PRODUCT_REFERENCE` (required): Carved Moorish stucco archway (`@PRODUCT_REFERENCE`) framing sunlit courtyard bitter-orange trees heavy with bright fruit
- `@LOCATION_REFERENCE` (required): Quiet geometric azulejo-tiled Andalusian palace courtyard (`@LOCATION_REFERENCE`) with gentle marble fountain
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet geometric azulejo-tiled Andalusian palace courtyard (`@LOCATION_REFERENCE`) with gentle marble fountain)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Carved Moorish stucco archway (`@PRODUCT_REFERENCE`) framing sunlit courtyard bitter-orange trees heavy with bright fruit)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Smooth 28mm glide past geometric azulejo tile dado beneath shaded `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, sunlit bitter-orange trees heavy with bright fruit gleam around marble fountain.

## Main Production Prompt

### A. Video Objective
Showcase fragrant courtyard harmony and Mudéjar geometric craft.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Carved Moorish stucco archway (`@PRODUCT_REFERENCE`) framing sunlit courtyard bitter-orange trees heavy with bright fruit.

### D. Environment, Physical Geography & Prop Continuity
Quiet geometric azulejo-tiled Andalusian palace courtyard (`@LOCATION_REFERENCE`) with gentle marble fountain. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
28mm wide gimbal gliding smoothly from shaded colonnade into sunlit orange patio, 24fps.

### F. Lighting
Warm 4500K Andalusian morning sunlight illuminating glossy citrus leaves and carved stucco.

### G. Motion, Physics & Action Timing
0–4s: Smooth 28mm glide past geometric azulejo tile dado beneath shaded `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, sunlit bitter-orange trees heavy with bright fruit gleam around marble fountain.

### H. Audio
Gentle central marble fountain water trickle and quiet morning courtyard birdsong. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid crowded tour groups blocking fountain, plastic barriers, harsh glare, or flickering tiles.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by 2026 Seville Moorish orange-tree palace courtyard Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
