# AA-039: Cappadocia Dawn Hot-Air Balloon Burner Roar

Category: Action and Adventure
Subcategory: Scenic Aerial Adventure
Concept ID: AA-039
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Travel & adventure storytellers
Recommended Platform: Instagram Reels, YouTube Shorts, TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Combine tactile basket close-up action with breathtaking sunrise valley panorama.

## Visual Hook

Roaring 3-meter golden propane flame illuminating a woven basket rising above fifty glowing balloons at dawn.

## Creative Objective

Teach intense overhead orange burner glow warming faces against cool dawn valley.

## Why This Concept Works

Roaring balloon burners at sunrise blend cozy awe with genuine aerial adventure.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Adventurous pilot pulling brass propane valve inside woven wicker basket looking out over dozens of rising balloons.
- `@PRODUCT_REFERENCE` (required): Twin overhead propane burners blasting bright golden flame into giant striped nylon envelope.
- `@LOCATION_REFERENCE` (required): Surreal misty volcanic fairy-chimney valley dotted with colorful dawn hot-air balloons.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Adventurous pilot pulling brass propane valve inside woven wicker basket looking out over dozens of rising balloons.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Surreal misty volcanic fairy-chimney valley dotted with colorful dawn hot-air balloons.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Twin overhead propane burners blasting bright golden flame into giant striped nylon envelope.)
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
Pilot yanks brass burner lever; twin roaring golden flames shoot skyward lighting colorful nylon canopy.

Scene 2 (7–15s):
Duration: 8 seconds.
Basket rises silently above misty rock spires as dozens of glowing balloons drift gently across horizon.

## Main Production Prompt

### A. Video Objective
Teach intense overhead orange burner glow warming faces against cool dawn valley.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Adventurous pilot pulling brass propane valve inside woven wicker basket looking out over dozens of rising balloons.. Twin overhead propane burners blasting bright golden flame into giant striped nylon envelope..

### D. Environment, Physical Geography & Prop Continuity
Surreal misty volcanic fairy-chimney valley dotted with colorful dawn hot-air balloons.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 24mm wide basket-corner shot tilting up from roaring orange flame out across balloon-filled valley.

### F. Lighting
Fierce warm orange propane flame inside dark envelope against pastel rose-blue sunrise sky.

### G. Motion, Physics & Action Timing
Pilot yanks brass burner lever; twin roaring golden flames shoot skyward lighting colorful nylon canopy. Basket rises silently above misty rock spires as dozens of glowing balloons drift gently across horizon.

### H. Audio
Loud sudden roaring propane burner blast dropping abruptly into peaceful high-altitude silence.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
burning catching fire envelope, warped balloon shape, extra limbs, watermark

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

- Inspired by Inspired by Cappadocia sunrise balloon reels on Instagram (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
