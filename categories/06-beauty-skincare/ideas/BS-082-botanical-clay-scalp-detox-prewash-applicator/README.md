# BS-082: The Precision Nozzle Botanical Scalp Pre-Wash

Category: Beauty and Skincare Advertisements
Subcategory: Scalp Care & Detox
Concept ID: BS-082
Target Audience: Haircare & scalp-health buyers aged 20–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a bright bathroom mirror (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` parts her dry hair and glides the angled nozzle of an exfoliating botanical scalp pre-wash (`@PRODUCT_REFERENCE`) cleanly along her scalp.

## Creative Objective

Showcase targeted zero-waste root application over messy hands.

## Why This Concept Works

Pointed-nozzle scalp treatments look hyper-satisfying and immediately explain the product mechanism.

## Visual Hook

An angled precision nozzle glides straight down a clean hair part—delivering exfoliating scalp serum straight to roots with zero waste.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with parted dry hair wearing a clean cream spa towel wrap.
- `@PRODUCT_REFERENCE`: Slim matte-ivory bottle fitted with an angled precision scalp-applicator nozzle (`@PRODUCT_REFERENCE`) laying a clean cool line of gentle AHA botanical scalp serum along a hair part.
- `@LOCATION_REFERENCE`: Bright sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with parted dry hair wearing a clean cream spa towel wrap)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Slim matte-ivory bottle fitted with an angled precision scalp-applicator nozzle (`@PRODUCT_REFERENCE`) laying a clean cool line of gentle AHA botanical scalp serum along a hair part)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` places the angled nozzle tip of `@PRODUCT_REFERENCE` cleanly at the front hairline part.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the nozzle smoothly backward along the part line, leaving a neat cooling line of clear serum.

## Main Production Prompt

### A. Video Objective
Showcase targeted zero-waste root application over messy hands.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with parted dry hair wearing a clean cream spa towel wrap applying/demonstrating Slim matte-ivory bottle fitted with an angled precision scalp-applicator nozzle (`@PRODUCT_REFERENCE`) laying a clean cool line of gentle AHA botanical scalp serum along a hair part.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro locked on the clean center hair part, 24fps.

### F. Lighting
Bright clean morning window daylight (5100K) catching clean parted scalp and clear gel line.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` places the angled nozzle tip of `@PRODUCT_REFERENCE` cleanly at the front hairline part.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the nozzle smoothly backward along the part line, leaving a neat cooling line of clear serum.

### H. Audio
Serene quiet morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid messy dripping gel down forehead, tangled frizz, garbled bottle labels, or distorted fingers.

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
