# FB-070: The Warm Dark Chocolate Molten Lava Cake Spoon Break

Category: Food and Beverage Commercials
Subcategory: Frozen Desserts & Patisserie
Concept ID: FB-070
Target Audience: Dessert lovers and restaurant guests aged 18–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a candlelit bistro table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` breaks gently into a warm chocolate fondant cake (`@PRODUCT_REFERENCE`), releasing molten dark ganache toward vanilla gelato.

## Creative Objective

Show velvety cocoa viscosity, rising warmth, and hot-cold contrast.

## Why This Concept Works

The molten chocolate river break remains an evergreen high-craving dessert hook.

## Visual Hook

A gold dessert spoon breaks a crisp baked chocolate shell—unleashing a warm glossy river of molten 70% dark cacao.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) holding a clean matte-gold dessert spoon.
- `@PRODUCT_REFERENCE`: Warm dusted dark chocolate fondant cake (`@PRODUCT_REFERENCE`) releasing a glossy river of molten 70% cacao ganache beside vanilla bean gelato.
- `@LOCATION_REFERENCE`: Dark slate dessert plate on a candlelit bistro table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) holding a clean matte-gold dessert spoon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark slate dessert plate on a candlelit bistro table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm dusted dark chocolate fondant cake (`@PRODUCT_REFERENCE`) releasing a glossy river of molten 70% cacao ganache beside vanilla bean gelato)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of warm cacao-dusted chocolate fondant (`@PRODUCT_REFERENCE`) beside pale vanilla gelato.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses the spoon gently through the top crust, unleashing glossy molten ganache.

## Main Production Prompt

### A. Video Objective
Show velvety cocoa viscosity, rising warmth, and hot-cold contrast.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) holding a clean matte-gold dessert spoon preparing/serving Warm dusted dark chocolate fondant cake (`@PRODUCT_REFERENCE`) releasing a glossy river of molten 70% cacao ganache beside vanilla bean gelato.

### D. Environment, Physical Geography & Prop Continuity
Dark slate dessert plate on a candlelit bistro table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at plate level, 24fps.

### F. Lighting
Warm 3300K bistro spot light catching glossy liquid ganache sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of warm cacao-dusted chocolate fondant (`@PRODUCT_REFERENCE`) beside pale vanilla gelato.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses the spoon gently through the top crust, unleashing glossy molten ganache.

### H. Audio
Soft delicate crust break and quiet evening bistro ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry muffin crumb, grainy curdled sauce, melting soup mess, or distorted fingers.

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
