# CG-078: 3D Macro Golden Honey Dipper Pour

Category: 3D Animation and CGI
Subcategory: Satisfying 3D Loops
Concept ID: CG-078
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Food 3D artists, ASMR loop creators
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Appetizing 3D fluid-viscosity honey-coiling study showcasing realistic amber light transmission.

## Visual Hook

Thick translucent amber 3D honey coils in hypnotic figure-eight ribbons off grooved oak.

## Creative Objective

Teach authentic coiling-rope fluid viscosity of honey folding smoothly onto itself.

## Why This Concept Works

Slow-motion coiling honey is universally hypnotic and appetizing.

## Required References

- `@PRODUCT_REFERENCE` (required): Wooden honey dipper twisting slowly above translucent glowing amber honey folding cleanly.
- `@LOCATION_REFERENCE` (required): Warm sunlit minimalist cream ceramic breakfast stage.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit minimalist cream ceramic breakfast stage.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wooden honey dipper twisting slowly above translucent glowing amber honey folding cleanly.)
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
Grooved beechwood dipper holds thick glistening droplet of translucent golden honey.

Scene 2 (5–10s):
Duration: 5 seconds.
Honey streams slowly downward coiling gracefully in smooth overlapping ribbon folds.

## Main Production Prompt

### A. Video Objective
Teach authentic coiling-rope fluid viscosity of honey folding smoothly onto itself.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Wooden honey dipper twisting slowly above translucent glowing amber honey folding cleanly..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit minimalist cream ceramic breakfast stage.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm macro studio lock-off framing grooved wooden dipper and coiling amber ribbon.

### F. Lighting
Warm sunlit backlight glowing brilliantly through translucent golden-amber honey.

### G. Motion, Physics & Action Timing
Grooved beechwood dipper holds thick glistening droplet of translucent golden honey. Honey streams slowly downward coiling gracefully in smooth overlapping ribbon folds.

### H. Audio
Subtle thick silky honey *SHH-DRIP* resonance, warm acoustic morning chime.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
watery thin yellow liquid splashing, opaque plastic syrup, blurry wood, watermark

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

- Inspired by Inspired by Houdini/C4D coiling-honey ASMR loops (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
