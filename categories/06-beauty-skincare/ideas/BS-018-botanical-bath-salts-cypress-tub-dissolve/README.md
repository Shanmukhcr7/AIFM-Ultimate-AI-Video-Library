# BS-018: The Hinoki & Dead-Sea Mineral Bath Salt Pour

Category: Beauty and Skincare Advertisements
Subcategory: Luxury Bath & Aromatherapy
Concept ID: BS-018
Target Audience: Wellness & home-spa shoppers aged 24–58
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Beside a steaming warm soaking tub (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tips a carved hinoki wood scoop of sparkling mineral bath crystals (`@PRODUCT_REFERENCE`) cleanly into clear warm water as delicate steam rises.

## Creative Objective

Show pure natural crystal minerals and serene restorative bath ceremony.

## Why This Concept Works

Wooden scoop + sparkling mineral crystals falling into steaming clear water feels deeply calming.

## Visual Hook

A carved wooden scoop tips sparkling mineral bath crystals smoothly into steaming clear tub water—swirling softly as they dissolve.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean rolled natural linen sleeve holding a carved hinoki wood scoop.
- `@PRODUCT_REFERENCE`: Coarse translucent pale-pink Himalayan & Dead-Sea mineral bath crystals (`@PRODUCT_REFERENCE`) infused with dried hinoki cypress needles.
- `@LOCATION_REFERENCE`: Steaming clear warm ceramic soaking tub (`@LOCATION_REFERENCE`) in soft late-afternoon bathroom light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean rolled natural linen sleeve holding a carved hinoki wood scoop)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Steaming clear warm ceramic soaking tub (`@LOCATION_REFERENCE`) in soft late-afternoon bathroom light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Coarse translucent pale-pink Himalayan & Dead-Sea mineral bath crystals (`@PRODUCT_REFERENCE`) infused with dried hinoki cypress needles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` tilts the carved hinoki scoop above steaming clear water.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, sparkling mineral crystals cascade softly into the tub, rippling the warm surface before dissolving gently.

## Main Production Prompt

### A. Video Objective
Show pure natural crystal minerals and serene restorative bath ceremony.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean rolled natural linen sleeve holding a carved hinoki wood scoop applying/demonstrating Coarse translucent pale-pink Himalayan & Dead-Sea mineral bath crystals (`@PRODUCT_REFERENCE`) infused with dried hinoki cypress needles.

### D. Environment, Physical Geography & Prop Continuity
Steaming clear warm ceramic soaking tub (`@LOCATION_REFERENCE`) in soft late-afternoon bathroom light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at water surface height, 24fps.

### F. Lighting
Warm 4200K late-afternoon window light backlighting rising bath steam and falling crystals.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` tilts the carved hinoki scoop above steaming clear water.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, sparkling mineral crystals cascade softly into the tub, rippling the warm surface before dissolving gently.

### H. Audio
Crisp crystalline salt cascade plink-splash into warm water and serene quiet spa stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bright neon blue dye clouds, giant fake bubble mountains, plastic scoops, or distorted fingers.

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
- **Duration:** 10 seconds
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
