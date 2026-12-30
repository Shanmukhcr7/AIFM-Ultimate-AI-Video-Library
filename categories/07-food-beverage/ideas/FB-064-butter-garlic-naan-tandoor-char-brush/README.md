# FB-064: The Blistered Garlic Naan Melted Butter Brush

Category: Food and Beverage Commercials
Subcategory: Regional & Heritage Cuisine
Concept ID: FB-064
Target Audience: Foodies and restaurant diners aged 18–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a dark slate kitchen pass (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sweeps warm melted butter across freshly baked blistered garlic naan (`@PRODUCT_REFERENCE`), lifting rich steam.

## Creative Objective

Show pillowy char blisters, glossy butter sheen, and vibrant cilantro fleck.

## Why This Concept Works

Brushing melted butter over steaming blistered naan triggers immediate appetite.

## Visual Hook

Warm melted butter sweeps across blistered, steaming tandoor bubbles—turning crisp garlic naan glossy gold.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) holding a natural bristle pastry brush.
- `@PRODUCT_REFERENCE`: Hot pillowy blistered garlic naan (`@PRODUCT_REFERENCE`) studded with roasted garlic bits and fresh chopped cilantro.
- `@LOCATION_REFERENCE`: Warm hammered copper platter on a dark slate kitchen pass (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) holding a natural bristle pastry brush)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm hammered copper platter on a dark slate kitchen pass (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hot pillowy blistered garlic naan (`@PRODUCT_REFERENCE`) studded with roasted garlic bits and fresh chopped cilantro)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of steaming blistered garlic naan (`@PRODUCT_REFERENCE`) resting fresh on hammered copper.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the butter brush smoothly over charred blisters, leaving glossy golden sheen.

## Main Production Prompt

### A. Video Objective
Show pillowy char blisters, glossy butter sheen, and vibrant cilantro fleck.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) holding a natural bristle pastry brush preparing/serving Hot pillowy blistered garlic naan (`@PRODUCT_REFERENCE`) studded with roasted garlic bits and fresh chopped cilantro.

### D. Environment, Physical Geography & Prop Continuity
Warm hammered copper platter on a dark slate kitchen pass (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 30-degree angle, 24fps.

### F. Lighting
Warm 3600K pass lamp highlighting glistening butter and rising warm steam.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of steaming blistered garlic naan (`@PRODUCT_REFERENCE`) resting fresh on hammered copper.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the butter brush smoothly over charred blisters, leaving glossy golden sheen.

### H. Audio
Soft warm brush glide and delicate tandoor crust crackle. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry pale raw dough, burnt black ash, plastic brushes, or distorted fingers.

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
