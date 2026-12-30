# SE-087: The Pocket 1-Inch Gimbal Camera Neon Rain Walk

Category: Smartphone and Electronics Advertisements
Subcategory: Cameras & Creator Gear
Concept ID: SE-087
Target Audience: Solo travel vloggers and street cinematographers aged 18–40
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking through a rain-slicked evening city street (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` holds a pocket 1-inch gimbal camera (`@PRODUCT_REFERENCE`) in one hand while its 3-axis head stays locked level despite natural footsteps.

## Creative Objective

Demonstrate discreet pocket-sized cinema stabilization in challenging night street light.

## Why This Concept Works

Showing tiny one-handed stabilization in moody rain reflections proves low-light travel capability instantly.

## Visual Hook

Fingertips twist a pocket-sized gimbal head smoothly upright as wet city reflections glide past in steady cinema motion.

## Required References

- `@PERSON_REFERENCE`: Solo creator (`@PERSON_REFERENCE`) wearing a clean charcoal trench coat holding a palm-sized gimbal camera.
- `@PRODUCT_REFERENCE`: Pocket-sized matte-black 1-inch sensor 3-axis gimbal camera (`@PRODUCT_REFERENCE`) with rotating vertical/horizontal grip screen (dark/off).
- `@LOCATION_REFERENCE`: Rain-slicked evening city crosswalk (`@LOCATION_REFERENCE`) glowing with soft warm shopfront neon and wet asphalt reflections.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Solo creator (`@PERSON_REFERENCE`) wearing a clean charcoal trench coat holding a palm-sized gimbal camera)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-slicked evening city crosswalk (`@LOCATION_REFERENCE`) glowing with soft warm shopfront neon and wet asphalt reflections)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pocket-sized matte-black 1-inch sensor 3-axis gimbal camera (`@PRODUCT_REFERENCE`) with rotating vertical/horizontal grip screen (dark/off))
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Tight medium tracking shot of `@PERSON_REFERENCE` walking steadily past wet storefront reflections holding `@PRODUCT_REFERENCE` effortlessly in one palm.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the 3-axis gimbal head of `@PRODUCT_REFERENCE` pans smoothly left with zero footstep jitter as rain-wet city bokeh drifts behind.

## Main Production Prompt

### A. Video Objective
Demonstrate discreet pocket-sized cinema stabilization in challenging night street light.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Solo creator (`@PERSON_REFERENCE`) wearing a clean charcoal trench coat holding a palm-sized gimbal camera interacting naturally with Pocket-sized matte-black 1-inch sensor 3-axis gimbal camera (`@PRODUCT_REFERENCE`) with rotating vertical/horizontal grip screen (dark/off).

### D. Environment, Physical Geography & Prop Continuity
Rain-slicked evening city crosswalk (`@LOCATION_REFERENCE`) glowing with soft warm shopfront neon and wet asphalt reflections. Fixed spatial positions throughout.

### E. Cinematography
50mm handheld-stabilized cinema lens tracking alongside the creator's hand at 24fps.

### F. Lighting
Warm amber street shopfront neon reflections (3400K) contrasting against cool blue wet asphalt twilight.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Tight medium tracking shot of `@PERSON_REFERENCE` walking steadily past wet storefront reflections holding `@PRODUCT_REFERENCE` effortlessly in one palm.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the 3-axis gimbal head of `@PRODUCT_REFERENCE` pans smoothly left with zero footstep jitter as rain-wet city bokeh drifts behind.

### H. Audio
Crisp footsteps on wet city pavement, soft rain drizzle hiss, and distant evening city hum. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shaky jittering gimbal head, extra lens barrels, garbled shop neon text, or distorted fingers.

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
