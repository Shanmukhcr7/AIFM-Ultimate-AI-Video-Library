# FB-049: The Golden Olive-Oil Focaccia Finger-Dimple Press

Category: Food and Beverage Commercials
Subcategory: Artisan Bread & Baking
Concept ID: FB-049
Target Audience: Home bakers and bakery lovers aged 18–55
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit bakery prep counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses oiled fingertips gently across pillowy fermented focaccia dough (`@PRODUCT_REFERENCE`), waking dozens of glossy air bubbles beneath golden olive oil and fresh rosemary.

## Creative Objective

Capture pure fermentation bounce and tactile baking joy.

## Why This Concept Works

Focaccia finger-dimpling is one of the most iconic, calming viral baking clips ever made.

## Visual Hook

Oiled fingertips press gently into cloud-soft fermented focaccia dough—creating dozens of bubbling golden olive-oil dimples.

## Required References

- `@PERSON_REFERENCE`: Baker's hands (`@PERSON_REFERENCE`) coated lightly in gleaming golden olive oil.
- `@PRODUCT_REFERENCE`: Jiggly fermented cloud-soft rosemary focaccia dough (`@PRODUCT_REFERENCE`) pooled in emerald-gold extra-virgin olive oil inside a dark sheet pan.
- `@LOCATION_REFERENCE`: Sunlit artisan bakery prep counter (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Baker's hands (`@PERSON_REFERENCE`) coated lightly in gleaming golden olive oil)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit artisan bakery prep counter (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Jiggly fermented cloud-soft rosemary focaccia dough (`@PRODUCT_REFERENCE`) pooled in emerald-gold extra-virgin olive oil inside a dark sheet pan)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as emerald-gold olive oil pools over pillowy raw fermented dough (`@PRODUCT_REFERENCE`).
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses fingertips smoothly into the dough, creating soft dimples and plump translucent air bubbles.

## Main Production Prompt

### A. Video Objective
Capture pure fermentation bounce and tactile baking joy.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Baker's hands (`@PERSON_REFERENCE`) coated lightly in gleaming golden olive oil preparing/serving Jiggly fermented cloud-soft rosemary focaccia dough (`@PRODUCT_REFERENCE`) pooled in emerald-gold extra-virgin olive oil inside a dark sheet pan.

### D. Environment, Physical Geography & Prop Continuity
Sunlit artisan bakery prep counter (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime angled 45 degrees above the sheet pan, 24fps.

### F. Lighting
Warm morning window sunbeams (4800K) catching glossy emerald-gold olive oil puddles.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as emerald-gold olive oil pools over pillowy raw fermented dough (`@PRODUCT_REFERENCE`).
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses fingertips smoothly into the dough, creating soft dimples and plump translucent air bubbles.

### H. Audio
Soft cushiony dough press squish, gentle olive oil shimmer, and quiet morning bakery stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flat dense cracker dough, burnt black pan, messy flour explosion, or distorted fingers.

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
