# FB-005: The Mirror-Gloss Dark Chocolate Ganache Tart Pour

Category: Food and Beverage Commercials
Subcategory: Patisserie & Desserts
Concept ID: FB-005
Target Audience: Dessert lovers and pastry shoppers aged 18–55
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a cool Carrara marble counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours warm mirror-gloss 70% dark chocolate ganache (`@PRODUCT_REFERENCE`) slowly into a crisp baked pastry tart shell until it levels into a liquid mirror.

## Creative Objective

Show velvety chocolate viscosity and artisanal patisserie precision.

## Why This Concept Works

Slow ribboning chocolate ganache folding into smooth ripples is pure dessert ASMR.

## Visual Hook

Thick mirror-gloss dark chocolate ganache ribbons slowly into a golden baked tart shell—folding in hypnotic glossy ripples.

## Required References

- `@PERSON_REFERENCE`: Pastry chef's hand (`@PERSON_REFERENCE`) wearing a clean crisp white chef cuff.
- `@PRODUCT_REFERENCE`: Silky mirror-gloss 70% dark chocolate ganache (`@PRODUCT_REFERENCE`) pouring in thick velvety ribbons into a crisp golden sablé pastry tart shell.
- `@LOCATION_REFERENCE`: Cool Carrara marble patisserie prep counter (`@LOCATION_REFERENCE`) in soft morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pastry chef's hand (`@PERSON_REFERENCE`) wearing a clean crisp white chef cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cool Carrara marble patisserie prep counter (`@LOCATION_REFERENCE`) in soft morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Silky mirror-gloss 70% dark chocolate ganache (`@PRODUCT_REFERENCE`) pouring in thick velvety ribbons into a crisp golden sablé pastry tart shell)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as warm glossy dark chocolate ganache (`@PRODUCT_REFERENCE`) begins ribboning smoothly into the crisp pastry shell.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, thick silky folds settle smoothly outward into an unbroken mirror-gloss chocolate surface.

## Main Production Prompt

### A. Video Objective
Show velvety chocolate viscosity and artisanal patisserie precision.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Pastry chef's hand (`@PERSON_REFERENCE`) wearing a clean crisp white chef cuff preparing/serving Silky mirror-gloss 70% dark chocolate ganache (`@PRODUCT_REFERENCE`) pouring in thick velvety ribbons into a crisp golden sablé pastry tart shell.

### D. Environment, Physical Geography & Prop Continuity
Cool Carrara marble patisserie prep counter (`@LOCATION_REFERENCE`) in soft morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime angled 45 degrees above the tart shell, 24fps.

### F. Lighting
Soft morning patisserie window light (4900K) creating crisp liquid mirror highlights on dark ganache.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as warm glossy dark chocolate ganache (`@PRODUCT_REFERENCE`) begins ribboning smoothly into the crisp pastry shell.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, thick silky folds settle smoothly outward into an unbroken mirror-gloss chocolate surface.

### H. Audio
Subtle quiet viscous chocolate pour and serene morning patisserie stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid lumpy grainy mud, overflowing messy table puddles, garbled bowl logos, or distorted fingers.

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
- **Duration:** 10 seconds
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
