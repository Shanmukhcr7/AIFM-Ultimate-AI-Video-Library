# FB-036: The Steaming Xiao Long Bao Bamboo Basket Lift

Category: Food and Beverage Commercials
Subcategory: Asian Gastronomy & Dim Sum
Concept ID: FB-036
Target Audience: Dim-sum lovers and foodies aged 18–52
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit dim-sum tea table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts the woven bamboo steamer lid smoothly upward, unveiling six delicate pleated soup dumplings (`@PRODUCT_REFERENCE`) shimmering through fragrant rising steam.

## Creative Objective

Capture authentic bamboo-steamer reveal drama and delicate pleat craft.

## Why This Concept Works

Lifting a bamboo steamer lid into rising backlit steam is an iconic dim-sum visual hook.

## Visual Hook

Lifting a woven bamboo steamer lid releases a sudden cloud of fragrant steam—revealing delicate pleated soup dumplings glistening inside.

## Required References

- `@PERSON_REFERENCE`: Chef's hands (`@PERSON_REFERENCE`) wearing a clean white apron cuff.
- `@PRODUCT_REFERENCE`: Woven bamboo steamer basket (`@PRODUCT_REFERENCE`) holding six delicate 18-pleat soup dumplings (xiao long bao) resting on cabbage leaves in fragrant rising steam.
- `@LOCATION_REFERENCE`: Warm sunlit dim-sum tea house oak table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hands (`@PERSON_REFERENCE`) wearing a clean white apron cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit dim-sum tea house oak table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Woven bamboo steamer basket (`@PRODUCT_REFERENCE`) holding six delicate 18-pleat soup dumplings (xiao long bao) resting on cabbage leaves in fragrant rising steam)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` grips the woven bamboo lid of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the lid lifts cleanly away as soft fragrant steam curls upward off delicate pleated soup dumplings.

## Main Production Prompt

### A. Video Objective
Capture authentic bamboo-steamer reveal drama and delicate pleat craft.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hands (`@PERSON_REFERENCE`) wearing a clean white apron cuff preparing/serving Woven bamboo steamer basket (`@PRODUCT_REFERENCE`) holding six delicate 18-pleat soup dumplings (xiao long bao) resting on cabbage leaves in fragrant rising steam.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit dim-sum tea house oak table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at steamer-rim height, 24fps.

### F. Lighting
Warm 4500K morning tea-house window light backlighting lush rising white steam.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` grips the woven bamboo lid of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the lid lifts cleanly away as soft fragrant steam curls upward off delicate pleated soup dumplings.

### H. Audio
Soft woven bamboo lid lift rustle, gentle steam puff hush, and quiet tea-house ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid torn burst soggy dough blobs, plastic steamer trays, garbled table menus, or distorted fingers.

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
