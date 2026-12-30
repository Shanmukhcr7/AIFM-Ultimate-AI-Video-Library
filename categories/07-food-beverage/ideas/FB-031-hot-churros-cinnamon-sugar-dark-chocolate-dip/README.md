# FB-031: The Crisp Cinnamon-Sugar Churro Thick Chocolate Dip

Category: Food and Beverage Commercials
Subcategory: Street Sweets & Confections
Concept ID: FB-031
Target Audience: Dessert lovers and street-food fans aged 16–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit café marble table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` dips a crisp ridged cinnamon-sugar churro (`@PRODUCT_REFERENCE`) smoothly into a ceramic cup of thick warm dark chocolate and lifts it coated in glossy velvet.

## Creative Objective

Show crisp star-ridged crust and thick European dipping chocolate viscosity.

## Why This Concept Works

Churro-in-thick-chocolate dips deliver instant indulgent dessert satisfaction.

## Visual Hook

A ridged golden cinnamon-sugar churro plunges deeply into thick molten dark chocolate—emerging coated in glossy velvet.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with natural skin texture wearing a clean cream knit sleeve.
- `@PRODUCT_REFERENCE`: Ridged golden-crisp cinnamon-sugar-dusted Spanish churro (`@PRODUCT_REFERENCE`) dipped deeply into a ceramic mug of thick velvety warm dark chocolate.
- `@LOCATION_REFERENCE`: Warm sunlit Madrid-style café marble table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with natural skin texture wearing a clean cream knit sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit Madrid-style café marble table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ridged golden-crisp cinnamon-sugar-dusted Spanish churro (`@PRODUCT_REFERENCE`) dipped deeply into a ceramic mug of thick velvety warm dark chocolate)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lowers the sugar-dusted tip of `@PRODUCT_REFERENCE` smoothly into thick dark chocolate.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` cleanly upward, revealing a thick glossy chocolate coat.

## Main Production Prompt

### A. Video Objective
Show crisp star-ridged crust and thick European dipping chocolate viscosity.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with natural skin texture wearing a clean cream knit sleeve preparing/serving Ridged golden-crisp cinnamon-sugar-dusted Spanish churro (`@PRODUCT_REFERENCE`) dipped deeply into a ceramic mug of thick velvety warm dark chocolate.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit Madrid-style café marble table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at cup rim height, 24fps.

### F. Lighting
Warm morning café sunlight (4700K) catching sparkling sugar crystals and glossy dark chocolate.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lowers the sugar-dusted tip of `@PRODUCT_REFERENCE` smoothly into thick dark chocolate.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` cleanly upward, revealing a thick glossy chocolate coat.

### H. Audio
Soft delicate chocolate dip and quiet morning café stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid watery thin cocoa water, soggy limp dough stick, garbled café cup logos, or distorted fingers.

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
