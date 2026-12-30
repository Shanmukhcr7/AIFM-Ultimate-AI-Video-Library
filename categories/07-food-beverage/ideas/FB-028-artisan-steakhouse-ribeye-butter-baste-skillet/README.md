# FB-028: The Cast-Iron Ribeye Thyme & Garlic Butter Baste

Category: Food and Beverage Commercials
Subcategory: Fine Dining & Culinary Craft
Concept ID: FB-028
Target Audience: Steakhouse diners and home chefs aged 22–58
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a tilted heavy cast-iron skillet (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` spoons foaming browned garlic-and-thyme butter repeatedly over a deeply seared prime ribeye (`@PRODUCT_REFERENCE`) in rich golden kitchen light.

## Creative Objective

Showcase classic French *arroser* basting craft and deep caramelized crust.

## Why This Concept Works

Foaming thyme-butter basting in cast iron is universally recognized as peak culinary technique.

## Visual Hook

Foaming golden browned butter infused with thyme and garlic cascades repeatedly over a deeply caramelized cast-iron ribeye crust.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) wearing a clean rolled black chef jacket cuff holding a brushed basting spoon.
- `@PRODUCT_REFERENCE`: Thick prime-cut crusted ribeye steak (`@PRODUCT_REFERENCE`) sizzling in a heavy cast-iron skillet with foaming golden browned butter, crushed garlic cloves, and fresh thyme sprigs.
- `@LOCATION_REFERENCE`: Warm evening restaurant kitchen pass (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) wearing a clean rolled black chef jacket cuff holding a brushed basting spoon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening restaurant kitchen pass (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick prime-cut crusted ribeye steak (`@PRODUCT_REFERENCE`) sizzling in a heavy cast-iron skillet with foaming golden browned butter, crushed garlic cloves, and fresh thyme sprigs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as foaming golden browned butter pools beside fresh thyme sprigs in the tilted skillet around `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` spoons foaming golden butter smoothly across the caramelized ribeye crust twice.

## Main Production Prompt

### A. Video Objective
Showcase classic French *arroser* basting craft and deep caramelized crust.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) wearing a clean rolled black chef jacket cuff holding a brushed basting spoon preparing/serving Thick prime-cut crusted ribeye steak (`@PRODUCT_REFERENCE`) sizzling in a heavy cast-iron skillet with foaming golden browned butter, crushed garlic cloves, and fresh thyme sprigs.

### D. Environment, Physical Geography & Prop Continuity
Warm evening restaurant kitchen pass (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime angled low over the tilted cast-iron rim, 24fps.

### F. Lighting
Warm 3500K kitchen overhead heat-lamp light catching foaming golden butter and caramelized crust.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as foaming golden browned butter pools beside fresh thyme sprigs in the tilted skillet around `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` spoons foaming golden butter smoothly across the caramelized ribeye crust twice.

### H. Audio
Crisp unmistakable foaming butter sizzle-pop in cast iron and quiet professional kitchen focus. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant uncontrollable grease fireballs, raw grey unseared meat, burnt black smoke, or distorted fingers.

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
