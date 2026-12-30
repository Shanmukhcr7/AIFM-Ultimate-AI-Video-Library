# FB-056: The Silky Roasted Pistachio Gelato Pozzetti Scoop

Category: Food and Beverage Commercials
Subcategory: Frozen Desserts & Patisserie
Concept ID: FB-056
Target Audience: Dessert lovers and gelateria buyers aged 16–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit Carrara marble gelateria counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` folds dense roasted pistachio gelato (`@PRODUCT_REFERENCE`) smoothly onto a golden waffle cone.

## Creative Objective

Convey dense authentic Italian gelato elasticity instead of icy commercial scoop.

## Why This Concept Works

Smooth spatola ribbons communicate creaminess and craft instantly.

## Visual Hook

A flat steel spatola folds dense, silky roasted pistachio gelato into a smooth ribbon—hugging a crisp waffle cone.

## Required References

- `@PERSON_REFERENCE`: Gelato maker's hand (`@PERSON_REFERENCE`) holding a traditional flat stainless spatola.
- `@PRODUCT_REFERENCE`: Dense velvety roasted Sicilian pistachio gelato (`@PRODUCT_REFERENCE`) folded cleanly onto a crisp waffle cone.
- `@LOCATION_REFERENCE`: Cool Carrara marble gelateria counter (`@LOCATION_REFERENCE`) in bright afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gelato maker's hand (`@PERSON_REFERENCE`) holding a traditional flat stainless spatola)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cool Carrara marble gelateria counter (`@LOCATION_REFERENCE`) in bright afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dense velvety roasted Sicilian pistachio gelato (`@PRODUCT_REFERENCE`) folded cleanly onto a crisp waffle cone)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as flat spatola glides smoothly through dense pistachio gelato (`@PRODUCT_REFERENCE`).
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the velvety ribbon neatly atop the crisp golden waffle cone.

## Main Production Prompt

### A. Video Objective
Convey dense authentic Italian gelato elasticity instead of icy commercial scoop.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Gelato maker's hand (`@PERSON_REFERENCE`) holding a traditional flat stainless spatola preparing/serving Dense velvety roasted Sicilian pistachio gelato (`@PRODUCT_REFERENCE`) folded cleanly onto a crisp waffle cone.

### D. Environment, Physical Geography & Prop Continuity
Cool Carrara marble gelateria counter (`@LOCATION_REFERENCE`) in bright afternoon light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at counter level, 24fps.

### F. Lighting
Bright soft 5000K Italian afternoon light highlighting creamy green-gold sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as flat spatola glides smoothly through dense pistachio gelato (`@PRODUCT_REFERENCE`).
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the velvety ribbon neatly atop the crisp golden waffle cone.

### H. Audio
Soft dense cream scrape and gentle waffle cone crunch. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid icy crystalline frost, neon green dye, melting soup puddles, or distorted fingers.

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
