# FB-040: The Caramelized Crème Brûlée Spoon Crack Macro

Category: Food and Beverage Commercials
Subcategory: Fine Dining Desserts
Concept ID: FB-040
Target Audience: Dessert lovers and French bistro fans aged 18–60
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a candlelit bistro table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps the glassy caramelized amber top of a crème brûlée (`@PRODUCT_REFERENCE`) gently with a silver spoon and cracks smoothly into velvety vanilla-bean custard.

## Creative Objective

Deliver the single most famous culinary sound-and-texture crack in dining.

## Why This Concept Works

The crème brûlée sugar crack is pure universal dessert ASMR.

## Visual Hook

Crack—silver spoon back taps once, then shatters cleanly through glassy amber caramelized sugar into silky vanilla-bean custard.

## Required References

- `@PERSON_REFERENCE`: Diner's hand (`@PERSON_REFERENCE`) holding a classic silver dessert spoon.
- `@PRODUCT_REFERENCE`: White porcelain ramekin (`@PRODUCT_REFERENCE`) holding silky vanilla-bean custard sealed beneath a glassy amber-brown torched caramelized sugar crust.
- `@LOCATION_REFERENCE`: Warm evening candlelit French bistro linen table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Diner's hand (`@PERSON_REFERENCE`) holding a classic silver dessert spoon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening candlelit French bistro linen table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (White porcelain ramekin (`@PRODUCT_REFERENCE`) holding silky vanilla-bean custard sealed beneath a glassy amber-brown torched caramelized sugar crust)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` taps the silver spoon lightly once against the glassy amber crust of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the silver spoon plunges cleanly through the crisp sugar crust, revealing velvety vanilla-bean custard beneath.

## Main Production Prompt

### A. Video Objective
Deliver the single most famous culinary sound-and-texture crack in dining.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Diner's hand (`@PERSON_REFERENCE`) holding a classic silver dessert spoon preparing/serving White porcelain ramekin (`@PRODUCT_REFERENCE`) holding silky vanilla-bean custard sealed beneath a glassy amber-brown torched caramelized sugar crust.

### D. Environment, Physical Geography & Prop Continuity
Warm evening candlelit French bistro linen table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked above the porcelain ramekin, 24fps.

### F. Lighting
Warm 3200K evening bistro candlelight reflecting off glassy amber sugar crust.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` taps the silver spoon lightly once against the glassy amber crust of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the silver spoon plunges cleanly through the crisp sugar crust, revealing velvety vanilla-bean custard beneath.

### H. Audio
Crisp unmistakable glassy caramelized-sugar crack-shatter and serene quiet evening bistro stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt black charcoal crust, watery runny soup custard, garbled plate logos, or distorted fingers.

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
