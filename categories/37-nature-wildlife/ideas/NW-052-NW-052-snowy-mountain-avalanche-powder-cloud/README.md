# NW-052: Distant Alpine Powder Avalanche Plume

Category: Nature and Wildlife Cinematics
Subcategory: Landscapes & Geology
Concept ID: NW-052
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Mountain documentary creators, Earth-force channels
Recommended Platform: YouTube Shorts / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Awe-inspiring distant natural-scale geology shot safely capturing mountain power.

## Visual Hook

Thousands of tons of cold white powder billow silently down a two-mile vertical Himalayan face.

## Creative Objective

Teach colossal billowing white powder-cloud turbulence dwarfing rocky cliffs.

## Why This Concept Works

Distant powder avalanches convey staggering mountain scale instantly.

## Required References

- `@PRODUCT_REFERENCE` (required): Towering billowing white powder-snow avalanche cascading majestically down distant empty alpine face.
- `@LOCATION_REFERENCE` (required): Colossal sunlit snow-covered Himalayan/Swiss mountain face seen from safe ridge.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Colossal sunlit snow-covered Himalayan/Swiss mountain face seen from safe ridge.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Towering billowing white powder-snow avalanche cascading majestically down distant empty alpine face.)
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
Jagged snow-laden vertical granite peak looms silent under crisp blue morning sky.

Scene 2 (7–15s):
Duration: 8 seconds.
Massive white powder cloud breaks cleanly down steep couloir billowing majestically across glacier.

## Main Production Prompt

### A. Video Objective
Teach colossal billowing white powder-cloud turbulence dwarfing rocky cliffs.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Towering billowing white powder-snow avalanche cascading majestically down distant empty alpine face..

### D. Environment, Physical Geography & Prop Continuity
Colossal sunlit snow-covered Himalayan/Swiss mountain face seen from safe ridge.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm telephoto compression from safe opposite ridge watching cascading white plume.

### F. Lighting
Crisp bright morning alpine sun sculpting towering billowing white powder clouds.

### G. Motion, Physics & Action Timing
Jagged snow-laden vertical granite peak looms silent under crisp blue morning sky. Massive white powder cloud breaks cleanly down steep couloir billowing majestically across glacier.

### H. Audio
Delayed deep earth-shaking mountain snow thunder *ROOOOAR* echoing across valley.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
skiers getting buried horror, CGI explosion fireballs, warped peaks, watermark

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

- Inspired by Inspired by safe-distance Himalayan powder-avalanche shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
