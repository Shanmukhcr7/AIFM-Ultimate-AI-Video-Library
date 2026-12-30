# FB-077: The Creamy Saffron Risotto Mantecatura Wave

Category: Food and Beverage Commercials
Subcategory: Fine Dining & Pasta
Concept ID: FB-077
Target Audience: Culinary enthusiasts and fine dining guests aged 24–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a warm kitchen pass (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` folds cold butter and Parmigiano into saffron risotto (`@PRODUCT_REFERENCE`), tossing a smooth glossy all'onda wave.

## Creative Objective

Demonstrate true creamy mantecatura texture and luminous saffron gold.

## Why This Concept Works

The all'onda risotto wave signals authentic Italian culinary mastery.

## Visual Hook

A quick wrist flick sends golden saffron risotto rolling in a single glossy, velvety all'onda wave.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) gripping the handle of a heavy copper sauté pan.
- `@PRODUCT_REFERENCE`: Luminous golden saffron risotto (`@PRODUCT_REFERENCE`) whipped with cold butter and aged Parmigiano-Reggiano into an all'onda wave.
- `@LOCATION_REFERENCE`: Warm stainless kitchen stove pass (`@LOCATION_REFERENCE`) in crisp spotlight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) gripping the handle of a heavy copper sauté pan)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm stainless kitchen stove pass (`@LOCATION_REFERENCE`) in crisp spotlight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Luminous golden saffron risotto (`@PRODUCT_REFERENCE`) whipped with cold butter and aged Parmigiano-Reggiano into an all'onda wave)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 50mm close-up of golden saffron risotto simmering gently inside the copper pan.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flicks the pan smoothly, rolling `@PRODUCT_REFERENCE` in a sleek velvety wave.

## Main Production Prompt

### A. Video Objective
Demonstrate true creamy mantecatura texture and luminous saffron gold.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) gripping the handle of a heavy copper sauté pan preparing/serving Luminous golden saffron risotto (`@PRODUCT_REFERENCE`) whipped with cold butter and aged Parmigiano-Reggiano into an all'onda wave.

### D. Environment, Physical Geography & Prop Continuity
Warm stainless kitchen stove pass (`@LOCATION_REFERENCE`) in crisp spotlight. Fixed spatial positions throughout.

### E. Cinematography
50mm prime at pan rim height, 24fps.

### F. Lighting
Warm 3800K pass spotlight gleaming across glossy emulsified risotto.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 50mm close-up of golden saffron risotto simmering gently inside the copper pan.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flicks the pan smoothly, rolling `@PRODUCT_REFERENCE` in a sleek velvety wave.

### H. Audio
Soft creamy pan fold and delicate steam whisper. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry clumpy sticky rice, watery separated soup, messy splatter, or distorted fingers.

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
