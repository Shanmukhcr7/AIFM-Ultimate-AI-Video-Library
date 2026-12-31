# ES-001: Kinetic Solar Roof Opening at Dawn

Category: Environment and Sustainability
Subcategory: Solar & Clean Energy
Concept ID: ES-001
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Clean-tech startups, architects, sustainability educators
Recommended Platform: YouTube Shorts / LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Biomimetic solar architecture responding organically to dawn sunlight.

## Visual Hook

A quiet eco-home roof unfolds like a giant cobalt flower as the first ray of sun hits the ridge.

## Creative Objective

Show clean energy as graceful living design rather than industrial hardware.

## Why This Concept Works

Nature-inspired engineering triggers wonder and high shareability on design feeds.

## Required References

- `@PRODUCT_REFERENCE` (required): Biomimetic photovoltaic roof panels unfolding like matte-cobalt flower petals to track early morning sun.
- `@LOCATION_REFERENCE` (required): Timber-and-glass eco-home nestled on misty green terraced hillside at golden hour.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Timber-and-glass eco-home nestled on misty green terraced hillside at golden hour.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Biomimetic photovoltaic roof panels unfolding like matte-cobalt flower petals to track early morning sun.)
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
Dewy cedar house rests in cool blue dawn mist while roof petals begin subtly parting.

Scene 2 (7–15s):
Duration: 8 seconds.
Golden sunbeams crest ridge; all eight solar petals open smoothly tilting toward warm light.

## Main Production Prompt

### A. Video Objective
Show clean energy as graceful living design rather than industrial hardware.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Biomimetic photovoltaic roof panels unfolding like matte-cobalt flower petals to track early morning sun..

### D. Environment, Physical Geography & Prop Continuity
Timber-and-glass eco-home nestled on misty green terraced hillside at golden hour.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm slow rising drone arc from misty valley floor up over unfolding solar petals.

### F. Lighting
Warm low-angle sunrise rim light glinting across deep cobalt monocrystalline cells.

### G. Motion, Physics & Action Timing
Dewy cedar house rests in cool blue dawn mist while roof petals begin subtly parting. Golden sunbeams crest ridge; all eight solar petals open smoothly tilting toward warm light.

### H. Audio
Soft hydraulic whisper, distant morning songbirds, crisp breeze through hillside pines.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
flickering solar grid, warped roof geometry, unnatural fast mechanical jerk, watermark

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

- Inspired by Inspired by biomimetic solar tracker architecture showcases (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
