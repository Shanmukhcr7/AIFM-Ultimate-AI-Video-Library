# SE-048: The Palm-Sized Matte Cinema Projector Patio Evening Setup

Category: Smartphone and Electronics Advertisements
Subcategory: Home Cinema & Projectors
Concept ID: SE-048
Target Audience: Design lovers, apartment renters, and backyard movie hosts aged 22–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On an evening rooftop patio table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sets down a can-sized portable projector (`@PRODUCT_REFERENCE`), tilts its gimbal lens upward toward the smooth stucco wall, and taps the top ring.

## Creative Objective

Showcase pocketable theater portability and built-in gimbal simplicity.

## Why This Concept Works

Tilting a tiny cylinder on its own built-in base eliminates bulky tripods visually.

## Visual Hook

A soda-can-sized cylinder tilts smoothly upward on its built-in gimbal—throwing a warm soft light beam onto a quiet stucco patio wall at dusk.

## Required References

- `@PERSON_REFERENCE`: Host (`@PERSON_REFERENCE`) wearing a relaxed terracotta linen overshirt.
- `@PRODUCT_REFERENCE`: Can-sized anodized-charcoal portable laser projector (`@PRODUCT_REFERENCE`) with pivoting gimbal base and recessed glass projection lens.
- `@LOCATION_REFERENCE`: Warm evening rooftop stone patio table (`@LOCATION_REFERENCE`) facing a smooth pale stucco wall with string lights softly glowing behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host (`@PERSON_REFERENCE`) wearing a relaxed terracotta linen overshirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening rooftop stone patio table (`@LOCATION_REFERENCE`) facing a smooth pale stucco wall with string lights softly glowing behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Can-sized anodized-charcoal portable laser projector (`@PRODUCT_REFERENCE`) with pivoting gimbal base and recessed glass projection lens)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` places `@PRODUCT_REFERENCE` onto the stone patio table and tilts its pivoting gimbal body cleanly upward.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the top touch ring gently, activating a soft warm light beam from the recessed glass lens toward the stucco wall.

## Main Production Prompt

### A. Video Objective
Showcase pocketable theater portability and built-in gimbal simplicity.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Host (`@PERSON_REFERENCE`) wearing a relaxed terracotta linen overshirt interacting naturally with Can-sized anodized-charcoal portable laser projector (`@PRODUCT_REFERENCE`) with pivoting gimbal base and recessed glass projection lens.

### D. Environment, Physical Geography & Prop Continuity
Warm evening rooftop stone patio table (`@LOCATION_REFERENCE`) facing a smooth pale stucco wall with string lights softly glowing behind. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens on smooth tripod push, 24fps, warm dusk ambiance.

### F. Lighting
Cool blue-hour twilight sky (6400K) balanced with warm 2700K patio string lights and subtle soft projection lens beam.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` places `@PRODUCT_REFERENCE` onto the stone patio table and tilts its pivoting gimbal body cleanly upward.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the top touch ring gently, activating a soft warm light beam from the recessed glass lens toward the stucco wall.

### H. Audio
Soft stone placement tap, smooth damped gimbal tilt hush, and quiet evening city breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled projected movie text on wall, oversized projector proportions, flickering string lights, or deformed hands.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
