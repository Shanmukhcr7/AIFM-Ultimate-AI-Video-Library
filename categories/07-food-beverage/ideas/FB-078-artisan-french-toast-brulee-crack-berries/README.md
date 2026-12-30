# FB-078: The Caramelized Crème Brûlée French Toast Spoon Crack

Category: Food and Beverage Commercials
Subcategory: Breakfast & Brunch
Concept ID: FB-078
Target Audience: Brunch diners and dessert café fans aged 18–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit marble table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps and cracks the glassy caramelized sugar shell atop thick brioche French toast (`@PRODUCT_REFERENCE`).

## Creative Objective

Pair crisp burnt-sugar crack audio with soft custardy brioche contrast.

## Why This Concept Works

Crème brûlée sugar taps deliver reliable viral ASMR satisfaction.

## Visual Hook

A silver spoon taps—shattering a glassy amber brûlée sugar crust atop warm custardy brioche French toast.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) tapping gently with the back of a silver teaspoon.
- `@PRODUCT_REFERENCE`: Thick custardy brioche French toast (`@PRODUCT_REFERENCE`) crowned with a glassy torched amber sugar crust and fresh raspberries.
- `@LOCATION_REFERENCE`: Sunlit pale marble brunch table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) tapping gently with the back of a silver teaspoon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pale marble brunch table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick custardy brioche French toast (`@PRODUCT_REFERENCE`) crowned with a glassy torched amber sugar crust and fresh raspberries)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of glassy torched amber sugar coating `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps cleanly, cracking the crisp caramel shell into glossy shards over soft custard.

## Main Production Prompt

### A. Video Objective
Pair crisp burnt-sugar crack audio with soft custardy brioche contrast.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) tapping gently with the back of a silver teaspoon preparing/serving Thick custardy brioche French toast (`@PRODUCT_REFERENCE`) crowned with a glassy torched amber sugar crust and fresh raspberries.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pale marble brunch table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 30-degree plate angle, 24fps.

### F. Lighting
Bright 4800K morning brunch sunlight glinting off glassy amber sugar crust.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of glassy torched amber sugar coating `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps cleanly, cracking the crisp caramel shell into glossy shards over soft custard.

### H. Audio
Crisp unmistakable glassy caramel sugar crack. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt bitter black tar, soggy collapsed bread, plastic cutlery, or distorted fingers.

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
