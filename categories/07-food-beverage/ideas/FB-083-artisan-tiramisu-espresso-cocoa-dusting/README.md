# FB-083: The Velvet Tiramisu Cocoa Cloud Dusting & Spoon Lift

Category: Food and Beverage Commercials
Subcategory: Frozen Desserts & Patisserie
Concept ID: FB-083
Target Audience: Dessert lovers and Italian dining fans aged 20–55
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a warm walnut table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sifts fine dark cocoa onto ivory mascarpone tiramisu (`@PRODUCT_REFERENCE`), then lifts a plush layered spoonful.

## Creative Objective

Show delicate cocoa-dusting atmosphere and creamy espresso layers.

## Why This Concept Works

Slow cocoa sifting + plush spoon lift creates an effortless luxury dessert feel.

## Visual Hook

Dark Dutch cocoa drifts like velvet snow onto whipped ivory mascarpone—before a spoon reveals espresso-soaked layers beneath.

## Required References

- `@PERSON_REFERENCE`: Pastry hand (`@PERSON_REFERENCE`) gently tapping a fine mesh cocoa sifter.
- `@PRODUCT_REFERENCE`: Chilled layered mascarpone tiramisu (`@PRODUCT_REFERENCE`) in a clear glass dish receiving a fine snow of rich dark Dutch cocoa.
- `@LOCATION_REFERENCE`: Warm walnut Italian trattoria table (`@LOCATION_REFERENCE`) in soft evening light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pastry hand (`@PERSON_REFERENCE`) gently tapping a fine mesh cocoa sifter)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut Italian trattoria table (`@LOCATION_REFERENCE`) in soft evening light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Chilled layered mascarpone tiramisu (`@PRODUCT_REFERENCE`) in a clear glass dish receiving a fine snow of rich dark Dutch cocoa)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as fine dark cocoa drifts downward over smooth ivory mascarpone (`@PRODUCT_REFERENCE`).
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a clean silver spoon dips smoothly and lifts a rich multi-layered bite.

## Main Production Prompt

### A. Video Objective
Show delicate cocoa-dusting atmosphere and creamy espresso layers.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Pastry hand (`@PERSON_REFERENCE`) gently tapping a fine mesh cocoa sifter preparing/serving Chilled layered mascarpone tiramisu (`@PRODUCT_REFERENCE`) in a clear glass dish receiving a fine snow of rich dark Dutch cocoa.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut Italian trattoria table (`@LOCATION_REFERENCE`) in soft evening light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime, 24fps.

### F. Lighting
Warm 3700K bistro side light illuminating drifting cocoa powder particles.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as fine dark cocoa drifts downward over smooth ivory mascarpone (`@PRODUCT_REFERENCE`).
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a clean silver spoon dips smoothly and lifts a rich multi-layered bite.

### H. Audio
Gentle sifter tap and soft spoon glide in quiet evening dining room. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry clumpy sponge cake, watery coffee soup, dirty smeared glass, or distorted fingers.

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
