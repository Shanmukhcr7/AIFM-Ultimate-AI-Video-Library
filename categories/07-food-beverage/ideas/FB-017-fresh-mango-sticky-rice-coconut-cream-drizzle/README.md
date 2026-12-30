# FB-017: The Thai Mango Sticky Rice Warm Coconut Drizzle

Category: Food and Beverage Commercials
Subcategory: Southeast Asian Desserts
Concept ID: FB-017
Target Audience: Food travelers and tropical dessert fans aged 18–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit teak table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` spoons thick snowy-white coconut cream smoothly over fanned golden mango and sticky rice (`@PRODUCT_REFERENCE`) sprinkled with toasted sesame seeds.

## Creative Objective

Show vibrant tropical golden-on-white-on-celadon contrast and silky coconut richness.

## Why This Concept Works

Golden mango + snowy coconut cream + celadon ceramic in palm shadows feels like instant vacation.

## Visual Hook

Thick snowy-white salted coconut cream ribbons slowly over glossy golden mango slices and pearl-like sticky rice.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean rolled natural linen cuff.
- `@PRODUCT_REFERENCE`: Glossy fanned slices of ripe golden Nam Dok Mai mango (`@PRODUCT_REFERENCE`) nestled beside pearl-white glutinous sticky rice and toasted sesame seeds on celadon ceramic.
- `@LOCATION_REFERENCE`: Sunlit tropical teak dining table (`@LOCATION_REFERENCE`) with soft palm-leaf shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean rolled natural linen cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit tropical teak dining table (`@LOCATION_REFERENCE`) with soft palm-leaf shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Glossy fanned slices of ripe golden Nam Dok Mai mango (`@PRODUCT_REFERENCE`) nestled beside pearl-white glutinous sticky rice and toasted sesame seeds on celadon ceramic)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up framing the glossy fanned golden mango and pearl sticky rice of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` drizzles thick snowy-white coconut cream smoothly across the rice and mango.

## Main Production Prompt

### A. Video Objective
Show vibrant tropical golden-on-white-on-celadon contrast and silky coconut richness.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean rolled natural linen cuff preparing/serving Glossy fanned slices of ripe golden Nam Dok Mai mango (`@PRODUCT_REFERENCE`) nestled beside pearl-white glutinous sticky rice and toasted sesame seeds on celadon ceramic.

### D. Environment, Physical Geography & Prop Continuity
Sunlit tropical teak dining table (`@LOCATION_REFERENCE`) with soft palm-leaf shadows. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at plate height, 24fps.

### F. Lighting
Warm crisp tropical sunlight (4700K) dappled gently across golden mango and celadon plate.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up framing the glossy fanned golden mango and pearl sticky rice of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` drizzles thick snowy-white coconut cream smoothly across the rice and mango.

### H. Audio
Soft creamy spoon drizzle and peaceful warm tropical garden breeze. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid green unripe fibrous mango, watery skim milk, plastic takeout box, or distorted fingers.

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
