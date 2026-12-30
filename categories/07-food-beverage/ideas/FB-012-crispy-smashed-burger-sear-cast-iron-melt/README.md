# FB-012: The Cast-Iron Lacy-Edge Smash Burger Cheese Melt

Category: Food and Beverage Commercials
Subcategory: Savory Street Food & Burgers
Concept ID: FB-012
Target Audience: Burger lovers and culinary foodies aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a hot seasoned cast-iron flat-top (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides a stainless spatula smoothly beneath crisp lacy-edged seared patties (`@PRODUCT_REFERENCE`) topped with melting golden cheddar and stacks them onto a toasted brioche bun.

## Creative Objective

Capture Maillard crust caramelization and rich cheddar melt sizzle.

## Why This Concept Works

Lacy caramelized edges sizzling on cast iron trigger immediate burger cravings.

## Visual Hook

Macro grill-level sizzle—crisp lacy caramelized burger edges gleam on seasoned cast iron beneath melting golden cheddar.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) wearing a black nitrile glove holding a stainless steel burger spatula.
- `@PRODUCT_REFERENCE`: Crisp lacy-edged seared double smash-burger patties (`@PRODUCT_REFERENCE`) sizzling on seasoned cast iron as golden aged-cheddar slices drape and melt.
- `@LOCATION_REFERENCE`: Warm evening open-kitchen flat-top grill counter (`@LOCATION_REFERENCE`) with soft culinary steam.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) wearing a black nitrile glove holding a stainless steel burger spatula)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening open-kitchen flat-top grill counter (`@LOCATION_REFERENCE`) with soft culinary steam)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp lacy-edged seared double smash-burger patties (`@PRODUCT_REFERENCE`) sizzling on seasoned cast iron as golden aged-cheddar slices drape and melt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm grill-level close-up of lacy seared edges of `@PRODUCT_REFERENCE` sizzling steadily as golden cheddar drapes smoothly over the crust.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` scrapes cleanly beneath the lacy crust with the steel spatula and lifts the double stack onto toasted brioche.

## Main Production Prompt

### A. Video Objective
Capture Maillard crust caramelization and rich cheddar melt sizzle.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) wearing a black nitrile glove holding a stainless steel burger spatula preparing/serving Crisp lacy-edged seared double smash-burger patties (`@PRODUCT_REFERENCE`) sizzling on seasoned cast iron as golden aged-cheddar slices drape and melt.

### D. Environment, Physical Geography & Prop Continuity
Warm evening open-kitchen flat-top grill counter (`@LOCATION_REFERENCE`) with soft culinary steam. Fixed spatial positions throughout.

### E. Cinematography
85mm low grill-level macro prime, 24fps.

### F. Lighting
Warm 3400K overhead kitchen hood light illuminating sizzling beef juices and golden cheddar.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm grill-level close-up of lacy seared edges of `@PRODUCT_REFERENCE` sizzling steadily as golden cheddar drapes smoothly over the crust.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` scrapes cleanly beneath the lacy crust with the steel spatula and lifts the double stack onto toasted brioche.

### H. Audio
Crisp unmistakable hot cast-iron beef sizzle, metallic spatula scrape, and subtle bun settle. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant greasy fire flames, raw pale grey meat, messy squished bun, or distorted gloves.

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
- **Duration:** 10 seconds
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
