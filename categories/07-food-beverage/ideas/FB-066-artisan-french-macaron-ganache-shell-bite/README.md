# FB-066: The Crisp Raspberry Macaron Shell Crack & Velvet Ganache

Category: Food and Beverage Commercials
Subcategory: Artisan Bakery & Pastry
Concept ID: FB-066
Target Audience: Patisserie shoppers and gift buyers aged 18–50
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Above a blush-cream marble pedestal (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` gently splits a pastel rose French macaron (`@PRODUCT_REFERENCE`), exposing crisp meringue shell and silky raspberry ganache.

## Creative Objective

Show delicate patisserie precision, smooth ruffled feet, and jewel-toned filling.

## Why This Concept Works

Macaron shell crackle + velvet core reveal communicates luxury patisserie craft.

## Visual Hook

Fingertips gently break a delicate pastel rose macaron—revealing crisp almond shell contrast and plush ruby raspberry ganache.

## Required References

- `@PERSON_REFERENCE`: Clean fingertips (`@PERSON_REFERENCE`) gently holding a pastel rose macaron.
- `@PRODUCT_REFERENCE`: Delicate matte-glossy pastel rose French macaron (`@PRODUCT_REFERENCE`) with ruffled feet and rich dark raspberry ganache core.
- `@LOCATION_REFERENCE`: Soft blush-cream marble patisserie pedestal (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Clean fingertips (`@PERSON_REFERENCE`) gently holding a pastel rose macaron)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Soft blush-cream marble patisserie pedestal (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Delicate matte-glossy pastel rose French macaron (`@PRODUCT_REFERENCE`) with ruffled feet and rich dark raspberry ganache core)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 100mm macro close-up of `@PRODUCT_REFERENCE` held steadily showing crisp ruffled macaron feet.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, fingertips break the macaron gently in half, revealing smooth ruby raspberry ganache.

## Main Production Prompt

### A. Video Objective
Show delicate patisserie precision, smooth ruffled feet, and jewel-toned filling.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Clean fingertips (`@PERSON_REFERENCE`) gently holding a pastel rose macaron preparing/serving Delicate matte-glossy pastel rose French macaron (`@PRODUCT_REFERENCE`) with ruffled feet and rich dark raspberry ganache core.

### D. Environment, Physical Geography & Prop Continuity
Soft blush-cream marble patisserie pedestal (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
100mm macro prime, 24fps.

### F. Lighting
Soft 5000K patisserie daylight wrapping delicate pastel almond shells.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 100mm macro close-up of `@PRODUCT_REFERENCE` held steadily showing crisp ruffled macaron feet.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, fingertips break the macaron gently in half, revealing smooth ruby raspberry ganache.

### H. Audio
Crisp airy almond meringue shell crack in quiet room tone. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cracked collapsed hollow shells, neon artificial pink dye, heavy crumbs, or distorted fingers.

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
