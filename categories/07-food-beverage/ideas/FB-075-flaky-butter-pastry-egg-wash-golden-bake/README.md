# FB-075: The Puff Pastry Braid Golden Egg-Wash Glaze

Category: Food and Beverage Commercials
Subcategory: Artisan Bakery & Pastry
Concept ID: FB-075
Target Audience: Home bakers and bakery brands aged 20–55
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a parchment-lined marble bench (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` brushes rich golden egg-yolk glaze smoothly across an intricate braided puff pastry (`@PRODUCT_REFERENCE`).

## Creative Objective

Show tactile baking prep, silky glaze sheen, and artisan pastry craft.

## Why This Concept Works

Pre-bake egg-wash glazing feels calm, satisfying, and deeply instructional.

## Visual Hook

Rich golden egg wash sweeps gently across braided butter dough—illuminating every crisp fold before the oven.

## Required References

- `@PERSON_REFERENCE`: Baker's hand (`@PERSON_REFERENCE`) holding a soft natural pastry brush.
- `@PRODUCT_REFERENCE`: Intricately braided raw butter puff pastry (`@PRODUCT_REFERENCE`) brushed smoothly with rich golden egg-yolk glaze.
- `@LOCATION_REFERENCE`: Cool parchment-lined baker's marble bench (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Baker's hand (`@PERSON_REFERENCE`) holding a soft natural pastry brush)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cool parchment-lined baker's marble bench (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Intricately braided raw butter puff pastry (`@PRODUCT_REFERENCE`) brushed smoothly with rich golden egg-yolk glaze)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of crisp matte raw laminated dough braids (`@PRODUCT_REFERENCE`).
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the soft brush evenly over the braids, turning them luminous golden.

## Main Production Prompt

### A. Video Objective
Show tactile baking prep, silky glaze sheen, and artisan pastry craft.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Baker's hand (`@PERSON_REFERENCE`) holding a soft natural pastry brush preparing/serving Intricately braided raw butter puff pastry (`@PRODUCT_REFERENCE`) brushed smoothly with rich golden egg-yolk glaze.

### D. Environment, Physical Geography & Prop Continuity
Cool parchment-lined baker's marble bench (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 30-degree angle, 24fps.

### F. Lighting
Soft 4800K bakery morning daylight catching glossy golden yolk streaks.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of crisp matte raw laminated dough braids (`@PRODUCT_REFERENCE`).
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the soft brush evenly over the braids, turning them luminous golden.

### H. Audio
Soft delicate bristle sweep over dough in quiet morning bakery. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid messy egg puddles flooding parchment, torn gray dough, plastic brushes, or distorted fingers.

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
