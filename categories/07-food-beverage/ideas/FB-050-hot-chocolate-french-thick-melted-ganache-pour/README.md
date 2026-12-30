# FB-050: The Parisian Thick Hot Chocolate Pitcher Pour

Category: Food and Beverage Commercials
Subcategory: Winter Café & Confections
Concept ID: FB-050
Target Audience: Café lovers and winter dessert buyers aged 18–58
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit Parisian marble table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours thick steaming liquid-velvet chocolat chaud (`@PRODUCT_REFERENCE`) smoothly from a white porcelain pitcher into a waiting teacup.

## Creative Objective

Show decadent thick melted-chocolate viscosity and timeless café warmth.

## Why This Concept Works

Thick glossy Parisian hot chocolate pouring like liquid satin wins massive winter saves.

## Visual Hook

Not watery cocoa powder—rich, liquid-velvet Parisian chocolat chaud pours thickly into porcelain beside cloud-soft chantilly cream.

## Required References

- `@PERSON_REFERENCE`: Server's hand (`@PERSON_REFERENCE`) wearing a crisp white café sleeve cuff.
- `@PRODUCT_REFERENCE`: Porcelain pouring pitcher (`@PRODUCT_REFERENCE`) streaming thick glossy Parisian chocolat chaud into a classic white porcelain cup beside whipped chantilly cream.
- `@LOCATION_REFERENCE`: Sunlit cozy Parisian café marble table (`@LOCATION_REFERENCE`) in crisp winter morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Server's hand (`@PERSON_REFERENCE`) wearing a crisp white café sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit cozy Parisian café marble table (`@LOCATION_REFERENCE`) in crisp winter morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Porcelain pouring pitcher (`@PRODUCT_REFERENCE`) streaming thick glossy Parisian chocolat chaud into a classic white porcelain cup beside whipped chantilly cream)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` tilts the porcelain pitcher of `@PRODUCT_REFERENCE` above the empty teacup.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, thick steaming liquid-velvet dark chocolate ribbons smoothly into the porcelain cup.

## Main Production Prompt

### A. Video Objective
Show decadent thick melted-chocolate viscosity and timeless café warmth.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Server's hand (`@PERSON_REFERENCE`) wearing a crisp white café sleeve cuff preparing/serving Porcelain pouring pitcher (`@PRODUCT_REFERENCE`) streaming thick glossy Parisian chocolat chaud into a classic white porcelain cup beside whipped chantilly cream.

### D. Environment, Physical Geography & Prop Continuity
Sunlit cozy Parisian café marble table (`@LOCATION_REFERENCE`) in crisp winter morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at teacup height, 24fps.

### F. Lighting
Warm crisp morning café window light (4700K) catching thick glossy chocolate folds and rising steam.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` tilts the porcelain pitcher of `@PRODUCT_REFERENCE` above the empty teacup.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, thick steaming liquid-velvet dark chocolate ribbons smoothly into the porcelain cup.

### H. Audio
Soft rich velvety thick pour sound, gentle porcelain pitcher lift, and quiet cozy café ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thin watery brown milk, marshmallow soup mess, garbled café napkin logos, or distorted fingers.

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
