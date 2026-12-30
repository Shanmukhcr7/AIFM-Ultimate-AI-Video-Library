# CB-017: Architectural Firm Studio Scale Model Daylight Study

Category: Corporate and Business Promotions
Subcategory: Architecture & Design Agency
Concept ID: CB-017
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Real estate developers, civic planners
Recommended Platform: Instagram, LinkedIn, Behance
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Demonstrate daylighting mastery and tactile craft before breaking ground.

## Visual Hook

Simulated golden sunbeam sweeping smoothly across miniature basswood balconies casting crisp architectural shadows.

## Creative Objective

Win commercial commissions by highlighting thoughtful spatial and sunlight engineering.

## Why This Concept Works

Watching real light travel across a physical scale model feels tactile and deeply architectural.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A 34-year-old lead architect in minimalist black turtleneck adjusting a tiny basswood louver on a scale model.
- `@PRODUCT_REFERENCE` (required): Intricate 1:100 basswood and frosted acrylic architectural tower scale model.
- `@LOCATION_REFERENCE` (required): Sunlit minimalist design studio with long birch tables, material sample boards, and tall industrial windows.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A 34-year-old lead architect in minimalist black turtleneck adjusting a tiny basswood louver on a scale model.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist design studio with long birch tables, material sample boards, and tall industrial windows.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Intricate 1:100 basswood and frosted acrylic architectural tower scale model.)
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
Architect's fingertips gently position a tiny basswood canopy piece onto the crisp architectural model.

Scene 2 (7–15s):
Duration: 8 seconds.
Warm directional sunbeam sweeps across the miniature courtyard, elongating crisp geometric shadows across birch wood.

## Main Production Prompt

### A. Video Objective
Win commercial commissions by highlighting thoughtful spatial and sunlight engineering.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A 34-year-old lead architect in minimalist black turtleneck adjusting a tiny basswood louver on a scale model.. Intricate 1:100 basswood and frosted acrylic architectural tower scale model..

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist design studio with long birch tables, material sample boards, and tall industrial windows.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Eye-level miniature slider glide right alongside the basswood model facade, 65mm macro prime.

### F. Lighting
Warm directional studio sun-lamp sweeping slowly from 15 to 60 degrees, soft cool skylight fill.

### G. Motion, Physics & Action Timing
Architect's fingertips gently position a tiny basswood canopy piece onto the crisp architectural model. Warm directional sunbeam sweeps across the miniature courtyard, elongating crisp geometric shadows across birch wood.

### H. Audio
Delicate wood tap, soft studio footsteps, calm quiet room tone.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped miniature walls, melting acrylic, giant distorted hands, flickering shadows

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

- Inspired by Inspired by architectural studio reels on Behance and Instagram (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
