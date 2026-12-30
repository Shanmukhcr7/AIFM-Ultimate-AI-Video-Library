# FB-097: The Chilled Ruby Watermelon Basil Cooler Ice Pour

Category: Food and Beverage Commercials
Subcategory: Craft Mocktails & Refreshers
Concept ID: FB-097
Target Audience: Summer beverage buyers and lifestyle audiences aged 16–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit poolside travertine table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours pressed ruby watermelon juice over crystal ice and basil leaves inside `@PRODUCT_REFERENCE`.

## Creative Objective

Convey crisp summer hydration and vibrant coral-emerald contrast.

## Why This Concept Works

Bright coral juice + emerald basil in summer sun radiates pure refreshment.

## Visual Hook

Luminous ruby-coral watermelon juice cascades over crystal ice and emerald basil—beading the glass in instant summer frost.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) pouring from a clear glass pitcher.
- `@PRODUCT_REFERENCE`: Chilled crystal glass (`@PRODUCT_REFERENCE`) packed with crystal ice, fresh basil leaves, and luminous ruby-coral pressed watermelon juice.
- `@LOCATION_REFERENCE`: Sun-drenched poolside travertine table (`@LOCATION_REFERENCE`) in bright summer sun.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) pouring from a clear glass pitcher)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sun-drenched poolside travertine table (`@LOCATION_REFERENCE`) in bright summer sun)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Chilled crystal glass (`@PRODUCT_REFERENCE`) packed with crystal ice, fresh basil leaves, and luminous ruby-coral pressed watermelon juice)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of crystal ice cubes and bright basil leaves nestled in chilled glass.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours bright ruby watermelon juice cleanly up to the rim.

## Main Production Prompt

### A. Video Objective
Convey crisp summer hydration and vibrant coral-emerald contrast.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) pouring from a clear glass pitcher preparing/serving Chilled crystal glass (`@PRODUCT_REFERENCE`) packed with crystal ice, fresh basil leaves, and luminous ruby-coral pressed watermelon juice.

### D. Environment, Physical Geography & Prop Continuity
Sun-drenched poolside travertine table (`@LOCATION_REFERENCE`) in bright summer sun. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at glass height, 24fps.

### F. Lighting
Bright crisp 5200K summer sunlight refracting through coral juice and ice.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of crystal ice cubes and bright basil leaves nestled in chilled glass.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours bright ruby watermelon juice cleanly up to the rim.

### H. Audio
Crisp ice crackle and refreshing liquid pour in bright summer breeze. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid artificial neon pink syrup, dull muddy water, plastic cups, or distorted fingers.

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
