# FB-095: The Cast-Iron Rosemary Garlic Butter Lamb Chop Baste

Category: Food and Beverage Commercials
Subcategory: BBQ & Slow-Smoked Grill
Concept ID: FB-095
Target Audience: Steakhouse diners and culinary creators aged 24–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a dark soapstone stove (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tilts a cast-iron skillet and rhythmically spoons foaming rosemary-garlic butter over seared lamb chops (`@PRODUCT_REFERENCE`).

## Creative Objective

Show classic French arrosé basting technique and crisp sear.

## Why This Concept Works

Brown-butter basting in cast iron is universally recognized as gourmet craft.

## Visual Hook

Foaming brown butter infused with fresh rosemary and crushed garlic spoons rhythmically over seared lamb chops.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) tilting a cast-iron skillet and spooning foaming herb butter.
- `@PRODUCT_REFERENCE`: Thick crusted lamb rib chops (`@PRODUCT_REFERENCE`) sizzling in golden foaming brown butter with crisp rosemary sprigs and crushed garlic.
- `@LOCATION_REFERENCE`: Dark soapstone bistro stove top (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) tilting a cast-iron skillet and spooning foaming herb butter)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark soapstone bistro stove top (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick crusted lamb rib chops (`@PRODUCT_REFERENCE`) sizzling in golden foaming brown butter with crisp rosemary sprigs and crushed garlic)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 50mm close-up of seared lamb chops (`@PRODUCT_REFERENCE`) resting beside foaming rosemary butter pool.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` scoops foaming golden butter cleanly across the seared meat surface.

## Main Production Prompt

### A. Video Objective
Show classic French arrosé basting technique and crisp sear.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) tilting a cast-iron skillet and spooning foaming herb butter preparing/serving Thick crusted lamb rib chops (`@PRODUCT_REFERENCE`) sizzling in golden foaming brown butter with crisp rosemary sprigs and crushed garlic.

### D. Environment, Physical Geography & Prop Continuity
Dark soapstone bistro stove top (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm prime angled over skillet rim, 24fps.

### F. Lighting
Warm 3700K pass spotlight gleaming across foaming golden butter.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 50mm close-up of seared lamb chops (`@PRODUCT_REFERENCE`) resting beside foaming rosemary butter pool.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` scoops foaming golden butter cleanly across the seared meat surface.

### H. Audio
Rich foaming brown-butter sizzle and gentle steel spoon dip. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt black bitter smoke cloud, gray boiled meat, messy splatters, or distorted fingers.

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
