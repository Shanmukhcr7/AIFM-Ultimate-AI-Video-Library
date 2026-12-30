# FB-062: The Cloud-Soft Japanese Soufflé Pancake Jiggle & Maple Pour

Category: Food and Beverage Commercials
Subcategory: Breakfast & Brunch
Concept ID: FB-062
Target Audience: Brunch lovers and café dessert fans aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a bright pale birch café table (`@LOCATION_REFERENCE`), tall soufflé pancakes (`@PRODUCT_REFERENCE`) settle with a soft bounce while `@PERSON_REFERENCE` pours warm amber maple syrup.

## Creative Objective

Show pillowy height, airy jiggle physics, and glossy maple glaze.

## Why This Concept Works

Soufflé pancake jiggle + maple cascade is a classic viral brunch visual.

## Visual Hook

Tall cloud-soft soufflé pancakes give a gentle pillowy jiggle—as warm amber maple syrup cascades over melting butter.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) tilting a small glass maple syrup pitcher.
- `@PRODUCT_REFERENCE`: Two tall cloud-soft golden Japanese soufflé pancakes (`@PRODUCT_REFERENCE`) topped with whipped salted butter and warm amber maple syrup.
- `@LOCATION_REFERENCE`: Bright minimalist pale birch café table (`@LOCATION_REFERENCE`) in soft morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) tilting a small glass maple syrup pitcher)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright minimalist pale birch café table (`@LOCATION_REFERENCE`) in soft morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Two tall cloud-soft golden Japanese soufflé pancakes (`@PRODUCT_REFERENCE`) topped with whipped salted butter and warm amber maple syrup)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as tall golden pancakes (`@PRODUCT_REFERENCE`) settle onto ceramic with a soft airy bounce.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours warm amber maple syrup smoothly over the melting butter pat.

## Main Production Prompt

### A. Video Objective
Show pillowy height, airy jiggle physics, and glossy maple glaze.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) tilting a small glass maple syrup pitcher preparing/serving Two tall cloud-soft golden Japanese soufflé pancakes (`@PRODUCT_REFERENCE`) topped with whipped salted butter and warm amber maple syrup.

### D. Environment, Physical Geography & Prop Continuity
Bright minimalist pale birch café table (`@LOCATION_REFERENCE`) in soft morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm prime at plate eye-level, 24fps.

### F. Lighting
Soft 5000K morning café window light illuminating fluffy edges and amber syrup sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as tall golden pancakes (`@PRODUCT_REFERENCE`) settle onto ceramic with a soft airy bounce.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours warm amber maple syrup smoothly over the melting butter pat.

### H. Audio
Gentle porcelain clink and quiet morning café ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flat dense rubbery discs, burnt black edges, artificial neon butter, or distorted fingers.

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

- **Formula:** `[CHARACTER/DISH SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking appetizing food texture, crust/liquid viscosity, and tableware geometry before video generation prevents morphing artifacts.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth tabletop slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the food/character and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal menu variations for instant visual consistency.
- Add menu typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form culinary ASMR & specialty food commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
