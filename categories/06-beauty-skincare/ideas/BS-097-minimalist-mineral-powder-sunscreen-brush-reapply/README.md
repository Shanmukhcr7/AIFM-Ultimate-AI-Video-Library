# BS-097: The Translucent Mineral SPF Brush On-the-Go Dust

Category: Beauty and Skincare Advertisements
Subcategory: SPF & Sun Protection
Concept ID: BS-097
Target Audience: Makeup wearers needing midday SPF reapplication aged 20–52
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Sitting on a sunlit café terrace (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides down the protective sleeve of a retractable mineral SPF brush (`@PRODUCT_REFERENCE`) and buffs invisible zinc protection lightly over her makeup.

## Creative Objective

Solve the biggest SPF pain point: reapplying sun protection over finished makeup.

## Why This Concept Works

Every makeup wearer asks how to reapply SPF at noon; retractable mineral brushes solve it visually.

## Visual Hook

Midday SPF reapplication without ruining makeup—a retractable mineral zinc brush dusts invisible protection smoothly across cheeks.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing tailored linen blazer and sunglasses pushed onto head.
- `@PRODUCT_REFERENCE`: Sleek matte-sand retractable mineral SPF 30 brush tube (`@PRODUCT_REFERENCE`) dusting weightless invisible zinc protection smoothly over midday makeup.
- `@LOCATION_REFERENCE`: Sunlit outdoor café terrace (`@LOCATION_REFERENCE`) in bright midday sun.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing tailored linen blazer and sunglasses pushed onto head)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit outdoor café terrace (`@LOCATION_REFERENCE`) in bright midday sun)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-sand retractable mineral SPF 30 brush tube (`@PRODUCT_REFERENCE`) dusting weightless invisible zinc protection smoothly over midday makeup)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Clean 50mm shot as `@PERSON_REFERENCE` retracts the collar of `@PRODUCT_REFERENCE` smoothly downward.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` buffs the soft brush lightly in circles across her cheekbone with zero makeup disturbance.

## Main Production Prompt

### A. Video Objective
Solve the biggest SPF pain point: reapplying sun protection over finished makeup.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing tailored linen blazer and sunglasses pushed onto head applying/demonstrating Sleek matte-sand retractable mineral SPF 30 brush tube (`@PRODUCT_REFERENCE`) dusting weightless invisible zinc protection smoothly over midday makeup.

### D. Environment, Physical Geography & Prop Continuity
Sunlit outdoor café terrace (`@LOCATION_REFERENCE`) in bright midday sun. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at café table height, 24fps.

### F. Lighting
Bright crisp midday outdoor daylight (5300K) showing zero chalky white dust.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Clean 50mm shot as `@PERSON_REFERENCE` retracts the collar of `@PRODUCT_REFERENCE` smoothly downward.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` buffs the soft brush lightly in circles across her cheekbone with zero makeup disturbance.

### H. Audio
Soft plush bristle sweep and quiet sunny café terrace ambiance. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant white flour cloud, chalky ghostly cast, garbled tube text, or distorted fingers.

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

- **Formula:** `[CHARACTER/PRODUCT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking natural skin texture, pore detail, and packaging geometry before video generation prevents plastic skin smoothing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth precision slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/product and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form clean-beauty & skincare commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
